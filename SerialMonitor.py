import sys
import serial
import serial.tools.list_ports
from datetime import datetime
import threading
import queue
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                            QWidget, QComboBox, QPushButton, QTextEdit, 
                            QLineEdit, QLabel, QCheckBox, QSpinBox,
                            QFileDialog, QAction, QMenuBar, QStatusBar)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QIcon

class SerialMonitor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowIcon(QIcon('SerialMonitor.ico'))
        self.serial_port = None
        self.receive_queue = queue.Queue()
        self.setWindowTitle("Serial Monitor")
        self.setGeometry(100, 100, 800, 600)
        
        # Create menu bar
        self.create_menu_bar()
        
        # Create main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QVBoxLayout(main_widget)
        
        # Create connection controls
        connection_layout = QHBoxLayout()
        
        # Port selection
        self.port_combo = QComboBox()
        self.port_combo.setMinimumWidth(150)
        self.refresh_ports()
        connection_layout.addWidget(QLabel("Port:"))
        connection_layout.addWidget(self.port_combo)
        
        # Refresh button
        self.refresh_button = QPushButton("Refresh")
        self.refresh_button.clicked.connect(self.refresh_ports)
        connection_layout.addWidget(self.refresh_button)
        
        # Baud rate selection
        self.baud_combo = QComboBox()
        self.baud_combo.addItems(["9600", "19200", "38400", "57600", "74880", "115200", "230400", "460800", "921600"])
        self.baud_combo.setCurrentText("115200")
        connection_layout.addWidget(QLabel("Baud:"))
        connection_layout.addWidget(self.baud_combo)
        
        # Connect/Disconnect button
        self.connect_button = QPushButton("Connect")
        self.connect_button.clicked.connect(self.toggle_connection)
        connection_layout.addWidget(self.connect_button)
        
        layout.addLayout(connection_layout)
        
        # Display options
        options_layout = QHBoxLayout()
        
        # Hex display checkbox
        self.hex_checkbox = QCheckBox("Hex Display")
        options_layout.addWidget(self.hex_checkbox)
        
        # Timestamp checkbox
        self.timestamp_checkbox = QCheckBox("Show Timestamps")
        options_layout.addWidget(self.timestamp_checkbox)
        
        # Line endings for sending
        options_layout.addWidget(QLabel("Line Ending:"))
        self.line_ending_combo = QComboBox()
        self.line_ending_combo.addItems(["None", "\\n", "\\r", "\\r\\n"])
        options_layout.addWidget(self.line_ending_combo)
        
        # Clear button
        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_display)
        options_layout.addWidget(self.clear_button)
        
        # Save button
        self.save_button = QPushButton("Save Log")
        self.save_button.clicked.connect(self.save_log)
        options_layout.addWidget(self.save_button)
        
        layout.addLayout(options_layout)
        
        # Main display area
        self.display = QTextEdit()
        self.display.setReadOnly(True)
        self.display.setFontFamily("Courier New")
        layout.addWidget(self.display)
        
        # Send area
        send_layout = QHBoxLayout()
        
        self.send_input = QLineEdit()
        self.send_input.returnPressed.connect(self.send_data)
        send_layout.addWidget(self.send_input)
        
        self.send_button = QPushButton("Send")
        self.send_button.clicked.connect(self.send_data)
        send_layout.addWidget(self.send_button)
        
        layout.addLayout(send_layout)
        
        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.update_status("Disconnected")
        
        # Timer for processing received data
        self.timer = QTimer()
        self.timer.timeout.connect(self.process_received_data)
        self.timer.start(50)  # Check every 50ms
        
    def create_menu_bar(self):
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        save_action = QAction("Save Log", self)
        save_action.triggered.connect(self.save_log)
        file_menu.addAction(save_action)
        
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # View menu
        view_menu = menubar.addMenu("View")
        
        hex_action = QAction("Hex Display", self, checkable=True)
        hex_action.triggered.connect(self.toggle_hex_display)
        view_menu.addAction(hex_action)
        
        timestamp_action = QAction("Show Timestamps", self, checkable=True)
        timestamp_action.triggered.connect(self.toggle_timestamps)
        view_menu.addAction(timestamp_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def refresh_ports(self):
        self.port_combo.clear()
        ports = serial.tools.list_ports.comports()
        for port in sorted(ports):
            self.port_combo.addItem(port.device)
    
    def toggle_connection(self):
        if self.serial_port and self.serial_port.is_open:
            self.disconnect_serial()
        else:
            self.connect_serial()
    
    def connect_serial(self):
        port = self.port_combo.currentText()
        baud = int(self.baud_combo.currentText())
        
        try:
            self.serial_port = serial.Serial(port, baud, timeout=0.05)
            self.serial_thread = threading.Thread(target=self.read_serial, daemon=True)
            self.serial_thread.start()
            self.connect_button.setText("Disconnect")
            self.update_status(f"Connected to {port} @ {baud} baud")
        except Exception as e:
            self.display.append(f"Error: {str(e)}")
            self.update_status(f"Connection failed: {str(e)}")
    
    def disconnect_serial(self):
        if self.serial_port and self.serial_port.is_open:
            self.serial_port.close()
        self.connect_button.setText("Connect")
        self.update_status("Disconnected")
    
    def read_serial(self):
        while self.serial_port and self.serial_port.is_open:
            try:
                data = self.serial_port.read(self.serial_port.in_waiting or 1)
                if data:
                    self.receive_queue.put(data)
            except Exception as e:
                self.receive_queue.put(f"Error: {str(e)}".encode())
                break
    
    def process_received_data(self):
        while not self.receive_queue.empty():
            data = self.receive_queue.get()
            
            try:
                if self.hex_checkbox.isChecked():
                    # Display as hex
                    hex_str = ' '.join(f'{b:02X}' for b in data)
                    display_text = hex_str
                else:
                    # Display as text
                    try:
                        display_text = data.decode('utf-8', errors='replace')
                    except UnicodeDecodeError:
                        display_text = str(data)
                
                if self.timestamp_checkbox.isChecked():
                    timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
                    display_text = f"[{timestamp}] {display_text}"
                
                self.display.moveCursor(self.display.textCursor().End)
                self.display.insertPlainText(display_text)
                self.display.moveCursor(self.display.textCursor().End)
                self.display.ensureCursorVisible() 
                self.display.repaint()              

            except Exception as e:
                self.display.append(f"Display error: {str(e)}")
    
    def send_data(self):
        if not self.serial_port or not self.serial_port.is_open:
            self.display.append("Not connected to any port")
            return
        
        text = self.send_input.text()
        if not text:
            return
        
        # Add line ending if selected
        line_ending = self.line_ending_combo.currentText()
        if line_ending == "None" or not line_ending.strip():
            text += "\n"  # <-- Force newline if nothing is set
        elif line_ending == "\\n":
            text += "\n"
        elif line_ending == "\\r":
            text += "\r"
        elif line_ending == "\\r\\n":
            text += "\r\n"
        
        try:
            self.serial_port.write(text.encode())
            self.serial_port.flush()
            self.send_input.clear()
        except Exception as e:
            self.display.append(f"Send error: {str(e)}")
    
    def clear_display(self):
        self.display.clear()
    
    def save_log(self):
        options = QFileDialog.Options()
        file_name, _ = QFileDialog.getSaveFileName(
            self, "Save Log", "", "Text Files (*.txt);;All Files (*)", options=options)
        
        if file_name:
            try:
                with open(file_name, 'w') as f:
                    f.write(self.display.toPlainText())
                self.status_bar.showMessage(f"Log saved to {file_name}", 3000)
            except Exception as e:
                self.display.append(f"Error saving log: {str(e)}")
    
    def update_status(self, message):
        self.status_bar.showMessage(message)
    
    def toggle_hex_display(self, checked):
        self.hex_checkbox.setChecked(checked)
    
    def toggle_timestamps(self, checked):
        self.timestamp_checkbox.setChecked(checked)
    
    def show_about(self):
        self.display.append("\nAdvanced Serial Monitor")
        self.display.append("Version 1.0")
        self.display.append("A comprehensive serial communication tool\n")
    
    def closeEvent(self, event):
        self.disconnect_serial()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    monitor = SerialMonitor()
    monitor.show()
    sys.exit(app.exec_())