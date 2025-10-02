"""
Serial communication handler for Serial Monitor application.
Manages serial port connections, data transmission, and port discovery with thread safety.
"""

import serial
import serial.tools.list_ports
import threading
import queue
import time
import logging
from typing import List, Optional, Callable, Dict, Any
# Import handling for both package and standalone execution
try:
    from ..config.settings import SERIAL_TIMEOUT
except ImportError:
    try:
        from config.settings import SERIAL_TIMEOUT
    except ImportError:
        # Fallback values if import fails
        SERIAL_TIMEOUT = 0.05


class SerialHandler:
    """Handles all serial communication operations with thread safety."""
    
    def __init__(self):
        self.serial_port: Optional[serial.Serial] = None
        self.receive_queue = queue.Queue(maxsize=1000)  # Prevent memory issues
        self.serial_thread: Optional[threading.Thread] = None
        self._is_connected = False
        self._stop_event = threading.Event()
        self._lock = threading.RLock()  # Reentrant lock for nested calls
        self._data_callback: Optional[Callable] = None
        self.logger = logging.getLogger(__name__)
        
        # Connection monitoring
        self._last_activity = time.time()
        self._connection_errors = 0
        self._max_connection_errors = 5
        
    def get_available_ports(self) -> List[Dict[str, Any]]:
        """
        Get list of available serial ports with detailed information.
        
        Returns:
            List of dictionaries with port information
        """
        try:
            ports = serial.tools.list_ports.comports()
            port_list = []
            
            for port in sorted(ports):
                try:
                    port_info = {
                        'device': port.device,
                        'name': port.name or 'Unknown',
                        'description': port.description or 'No description',
                        'manufacturer': getattr(port, 'manufacturer', 'Unknown'),
                        'vid': getattr(port, 'vid', None),
                        'pid': getattr(port, 'pid', None),
                        'serial_number': getattr(port, 'serial_number', None),
                        'location': getattr(port, 'location', None)
                    }
                    port_list.append(port_info)
                except Exception as e:
                    self.logger.warning(f"Error getting info for port {port.device}: {e}")
                    # Fallback to basic info
                    port_list.append({'device': port.device, 'name': port.device})
            
            return port_list
            
        except Exception as e:
            self.logger.error(f"Error listing ports: {e}")
            return []
    
    def connect(self, port: str, baud_rate: int, **kwargs) -> bool:
        """
        Connect to a serial port with enhanced error handling and validation.
        
        Args:
            port: Port name (e.g., 'COM3')
            baud_rate: Baud rate for communication
            **kwargs: Additional serial parameters
            
        Returns:
            True if connection successful, False otherwise
        """
        with self._lock:
            # Disconnect if already connected
            if self._is_connected:
                self.disconnect()
            
            try:
                # Validate port exists
                available_ports = [p['device'] for p in self.get_available_ports()]
                if port not in available_ports:
                    self.logger.error(f"Port {port} not available")
                    return False
                
                # Set default parameters
                connection_params = {
                    'port': port,
                    'baudrate': baud_rate,
                    'timeout': SERIAL_TIMEOUT,
                    'bytesize': kwargs.get('bytesize', serial.EIGHTBITS),
                    'parity': kwargs.get('parity', serial.PARITY_NONE),
                    'stopbits': kwargs.get('stopbits', serial.STOPBITS_ONE),
                    'xonxoff': kwargs.get('xonxoff', False),
                    'rtscts': kwargs.get('rtscts', False),
                    'dsrdtr': kwargs.get('dsrdtr', False)
                }
                
                # Create serial connection
                self.serial_port = serial.Serial(**connection_params)
                
                # Test connection
                if not self.serial_port.is_open:
                    self.serial_port.open()
                
                # Reset state
                self._is_connected = True
                self._stop_event.clear()
                self._connection_errors = 0
                self._last_activity = time.time()
                
                # Clear any existing data
                while not self.receive_queue.empty():
                    try:
                        self.receive_queue.get_nowait()
                    except queue.Empty:
                        break
                
                # Start reading thread
                self.serial_thread = threading.Thread(
                    target=self._read_serial, 
                    daemon=True,
                    name=f"SerialReader-{port}"
                )
                self.serial_thread.start()
                
                self.logger.info(f"Connected to {port} at {baud_rate} baud")
                return True
                
            except serial.SerialException as e:
                self.logger.error(f"Serial connection error: {e}")
                return False
            except Exception as e:
                self.logger.error(f"Unexpected connection error: {e}")
                return False
    
    def disconnect(self) -> bool:
        """
        Disconnect from the serial port.
        
        Returns:
            True if disconnection successful, False otherwise
        """
        try:
            self._is_connected = False
            if self.serial_port and self.serial_port.is_open:
                self.serial_port.close()
            return True
        except Exception as e:
            print(f"Disconnection error: {e}")
            return False
    
    def is_connected(self) -> bool:
        """
        Check if currently connected to a serial port.
        
        Returns:
            True if connected, False otherwise
        """
        return self._is_connected and self.serial_port and self.serial_port.is_open
    
    def send_data(self, data: bytes) -> bool:
        """
        Send data through the serial port.
        
        Args:
            data: Data to send
            
        Returns:
            True if sent successfully, False otherwise
        """
        if not self.is_connected():
            return False
            
        try:
            self.serial_port.write(data)
            self.serial_port.flush()
            return True
        except Exception as e:
            print(f"Send error: {e}")
            return False
    
    def _read_serial(self):
        """Internal method to continuously read from serial port."""
        while self._is_connected and self.serial_port and self.serial_port.is_open:
            try:
                # Read all available data to reduce system calls
                data = self.serial_port.read(self.serial_port.in_waiting or 1)
                if data:
                    self.receive_queue.put(data)
            except serial.SerialException as e:
                error_msg = f"Serial read error: {str(e)}"
                self.logger.error(error_msg)
                self.receive_queue.put(error_msg.encode())
                break
            except Exception as e:
                error_msg = f"Unexpected read error: {str(e)}"
                self.logger.error(error_msg)
                self.receive_queue.put(error_msg.encode())
                break
    
    def get_received_data(self) -> Optional[bytes]:
        """
        Get received data from the queue.
        
        Returns:
            Received data or None if queue is empty
        """
        try:
            return self.receive_queue.get_nowait()
        except queue.Empty:
            return None
    
    def has_received_data(self) -> bool:
        """
        Check if there's data in the receive queue.
        
        Returns:
            True if data available, False otherwise
        """
        return not self.receive_queue.empty()
    
    def get_all_received_data(self) -> List[bytes]:
        """
        Get all received data from the queue.
        
        Returns:
            List of received data packets
        """
        data_list = []
        try:
            while not self.receive_queue.empty():
                data = self.receive_queue.get_nowait()
                data_list.append(data)
        except queue.Empty:
            pass
        return data_list
    
    def get_connection_info(self) -> Optional[dict]:
        """
        Get information about the current connection.
        
        Returns:
            Dictionary with connection info or None if not connected
        """
        if not self.is_connected():
            return None
            
        return {
            'port': self.serial_port.port,
            'baudrate': self.serial_port.baudrate,
            'bytesize': self.serial_port.bytesize,
            'parity': self.serial_port.parity,
            'stopbits': self.serial_port.stopbits,
            'timeout': self.serial_port.timeout
        }