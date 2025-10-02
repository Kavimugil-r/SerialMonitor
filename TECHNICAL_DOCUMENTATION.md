# 📚 Serial Monitor - Complete Technical Documentation

## 📋 Table of Contents
1. [Architecture Deep Dive](#architecture-deep-dive)
2. [Module Documentation](#module-documentation)
3. [API Reference](#api-reference)
4. [Configuration Guide](#configuration-guide)
5. [Development Guide](#development-guide)
6. [Deployment Guide](#deployment-guide)
7. [Troubleshooting](#troubleshooting)

---

## 🏗️ Architecture Deep Dive

### Application Entry Point Flow
```mermaid
graph TB
    A[main.py] --> B[validate_environment]
    B --> C{PyQt5 Available?}
    C -->|Yes| D[GUI Mode Available]
    C -->|No| E[CLI Mode Only]
    D --> F{Command Line Args?}
    E --> F
    F -->|--gui| G[Force GUI Mode]
    F -->|--cli or commands| H[Force CLI Mode]
    F -->|Default| I[Auto Mode Selection]
    G --> J[src.gui_application.main]
    H --> K[serialmonitor_cli.main]
    I --> L{GUI Available?}
    L -->|Yes| J
    L -->|No| K
```

### GUI Architecture Pattern
The GUI follows the **Model-View-Controller (MVC)** pattern:

- **Model**: `SerialHandler`, `DataProcessor` - Business logic and data management
- **View**: PyQt5 widgets, `VSCodeTheme` - User interface presentation  
- **Controller**: `SerialMonitorGUI` class methods - User interaction handling

### Data Flow Architecture
```
Serial Port → SerialHandler → DataProcessor → GUI Display
     ↑              ↓              ↓           ↓
Error Handler ← Statistics ← Logging → Export Files
```

---

## 📦 Module Documentation

### main.py - Application Entry Point
**Purpose**: Smart entry point with environment validation and mode routing

**Key Functions**:
```python
def validate_environment() -> Tuple[bool, bool]:
    """
    Validate runtime environment and dependencies.
    
    Returns:
        Tuple[bool, bool]: (environment_ok, gui_available)
        
    Checks:
        - Python version >= 3.7
        - PyQt5 availability for GUI mode
        - pyserial library availability
    """

def main() -> int:
    """
    Main entry point with intelligent mode selection.
    
    Returns:
        int: Exit code (0 = success, 1 = error)
        
    Logic:
        1. Validate environment
        2. Parse command line arguments
        3. Determine execution mode (GUI/CLI)
        4. Launch appropriate interface
        5. Handle graceful shutdowns
    """
```

### src/gui_application.py - GUI Implementation
**Purpose**: Complete GUI application with professional features

**Main Class**: `SerialMonitorGUI(QMainWindow)`

#### Core Components
```python
class SerialMonitorGUI(QMainWindow):
    """Advanced Serial Monitor GUI with comprehensive features."""
    
    def __init__(self):
        # Core components initialization
        self.serial_handler = SerialHandler()
        self.data_processor = DataProcessor()
        
        # Application state management
        self.received_data_log = []      # List[Dict] - RX data log
        self.sent_data_log = []          # List[Dict] - TX data log  
        self.connection_stats = {}       # Dict - Connection metrics
        
        # User preferences
        self.settings = {}               # Dict - User settings
        self.data_filters = {}           # Dict - Data filtering rules
```

#### UI Creation Methods
```python
def _setup_window(self) -> None:
    """Configure main window properties with 7pt font."""
    
def _setup_menu(self) -> None:
    """Create comprehensive menu system with shortcuts."""
    
def _setup_ui(self) -> None:
    """Setup tabbed interface with splitter layout."""
    
def _create_control_panel(self, parent_splitter) -> None:
    """Create left control panel with all user controls."""
    
def _create_tabbed_display(self, parent_splitter) -> None:
    """Create main tabbed display area for data visualization."""
```

#### Data Handling Methods
```python
def _read_serial_data(self) -> None:
    """Read data from serial port with error handling."""
    
def _process_received_data(self, data: bytes) -> None:
    """Process incoming data with filtering and formatting."""
    
def _display_data(self, timestamp: str, direction: str, 
                  processed_data: str, raw_data: bytes) -> None:
    """Display data in appropriate tabs with color coding."""
    
def _send_data(self) -> None:
    """Send data with format conversion and logging."""
```

### src/core/serial_handler.py - Serial Communication Core
**Purpose**: Comprehensive serial port management

**Key Methods**:
```python
class SerialHandler:
    """Professional serial port communication handler."""
    
    def get_available_ports(self) -> List[PortInfo]:
        """
        Enumerate all available serial ports with detailed information.
        
        Returns:
            List[PortInfo]: List of available port information
            
        Features:
            - Cross-platform port detection
            - Detailed port information (description, manufacturer)
            - Port accessibility checking
        """
    
    def connect(self, port: str, baud_rate: int, 
                data_bits: int = 8, parity: str = 'N', 
                stop_bits: float = 1, rts: bool = False, 
                dtr: bool = False) -> bool:
        """
        Establish serial connection with comprehensive parameters.
        
        Args:
            port: Serial port identifier (e.g., 'COM3', '/dev/ttyUSB0')
            baud_rate: Communication speed
            data_bits: Number of data bits (5-8)
            parity: Parity setting ('N', 'E', 'O', 'M', 'S')
            stop_bits: Number of stop bits (1, 1.5, 2)
            rts: Request To Send flow control
            dtr: Data Terminal Ready flow control
            
        Returns:
            bool: True if connection successful
            
        Features:
            - Parameter validation
            - Connection state management
            - Error handling and recovery
        """
    
    def send_data(self, data: Union[str, bytes]) -> bool:
        """
        Send data to connected device with error handling.
        
        Args:
            data: Data to send (string or bytes)
            
        Returns:
            bool: True if send successful
            
        Features:
            - Automatic type conversion
            - Send confirmation
            - Error recovery
        """
    
    def read_available_data(self) -> Optional[bytes]:
        """
        Non-blocking read of available data.
        
        Returns:
            Optional[bytes]: Available data or None
            
        Features:
            - Non-blocking operation
            - Buffer management
            - Timeout handling
        """
```

### src/utils/data_processor.py - Data Processing Engine
**Purpose**: Advanced data processing and formatting

```python
class DataProcessor:
    """Advanced data processing with multiple format support."""
    
    def process_data(self, raw_data: bytes) -> str:
        """
        Process raw serial data for display.
        
        Args:
            raw_data: Raw bytes from serial port
            
        Returns:
            str: Formatted data for display
            
        Processing Pipeline:
            1. Character encoding detection
            2. Format conversion (text/hex/binary)
            3. Control character handling
            4. Timestamp addition
            5. Filtering application
        """
    
    def format_hex_data(self, data: bytes, group_size: int = 16) -> str:
        """Format binary data as hexadecimal with grouping."""
    
    def format_binary_data(self, data: bytes) -> str:
        """Format binary data as binary representation."""
    
    def apply_filters(self, data: str, filters: Dict) -> bool:
        """Apply user-defined filters to data."""
```

### src/utils/error_handler.py - Error Management System
**Purpose**: Centralized error handling and user feedback

```python
def get_error_handler() -> ErrorHandler:
    """Get singleton error handler instance."""

class ErrorHandler:
    """Centralized error handling with user-friendly feedback."""
    
    def handle_serial_error(self, error: Exception, context: str) -> None:
        """Handle serial communication errors with recovery suggestions."""
    
    def handle_ui_error(self, error: Exception, context: str) -> None:
        """Handle UI-related errors with user feedback."""
    
    def log_error(self, error: Exception, context: str, 
                  severity: str = "ERROR") -> None:
        """Log errors with context and severity level."""
```

### src/config/settings.py - Configuration Management
**Purpose**: Centralized application configuration

```python
# Application Identity
APP_NAME = "Serial Monitor - Professional Edition"
APP_VERSION = "2.0"
APP_ICON = "SerialMonitor.ico"

# UI Configuration
DEFAULT_WINDOW_WIDTH = 1200
DEFAULT_WINDOW_HEIGHT = 800
DEFAULT_WINDOW_X = 50
DEFAULT_WINDOW_Y = 50
FONT_FAMILY = "Consolas"
FONT_SIZE = 7  # Fixed as per user requirements

# Serial Communication
DEFAULT_BAUD_RATES = ["9600", "19200", "38400", "57600", "115200", "230400"]
DEFAULT_BAUD_RATE = "115200" 
SERIAL_READ_INTERVAL = 50  # milliseconds
CONNECTION_TIMEOUT = 5     # seconds

# Data Processing
MAX_DISPLAY_LINES = 1000
BUFFER_OVERFLOW_THRESHOLD = 10000
TIMESTAMP_FORMAT = "%H:%M:%S.%f"
TIMESTAMP_PRECISION = 3

# File Operations
LOG_FILE_EXTENSIONS = "Text Files (*.txt);;CSV Files (*.csv);;JSON Files (*.json);;All Files (*.*)"
DEFAULT_EXPORT_FORMAT = "txt"

# Performance Settings
UI_UPDATE_INTERVAL = 50    # milliseconds
STATISTICS_UPDATE_INTERVAL = 1000  # milliseconds
AUTO_SAVE_INTERVAL = 300   # seconds
```

### src/ui/vscode_theme.py - Professional Theming
**Purpose**: VSCode-inspired professional theming system

```python
class VSCodeTheme:
    """Professional VSCode-inspired theme system."""
    
    @staticmethod
    def get_stylesheet() -> str:
        """
        Get complete CSS stylesheet for VSCode-like appearance.
        
        Returns:
            str: Complete CSS stylesheet
            
        Features:
            - Dark theme with proper contrast
            - Professional color palette
            - Consistent spacing and typography
            - Hover and focus states
            - Accessibility considerations
        """
    
    @staticmethod
    def apply_theme(app: QApplication) -> None:
        """Apply theme to entire application."""
        
    @staticmethod
    def get_colors() -> Dict[str, str]:
        """Get theme color palette for programmatic use."""
```

---

## 🔧 API Reference

### SerialHandler API

#### Connection Management
```python
# Enumerate ports
ports = serial_handler.get_available_ports()
for port in ports:
    print(f"Port: {port.device}, Description: {port.description}")

# Connect with basic parameters
success = serial_handler.connect("COM3", 115200)

# Connect with advanced parameters
success = serial_handler.connect(
    port="COM3",
    baud_rate=115200,
    data_bits=8,
    parity='N',
    stop_bits=1,
    rts=True,
    dtr=False
)

# Check connection status
if serial_handler.is_connected():
    print("Connected successfully")

# Get connection details
info = serial_handler.get_connection_info()
print(f"Connected to {info['port']} at {info['baud_rate']} baud")
```

#### Data Operations
```python
# Send text data
serial_handler.send_data("Hello Arduino\n")

# Send binary data
serial_handler.send_data(b'\x01\x02\x03\x04')

# Read available data
data = serial_handler.read_available_data()
if data:
    print(f"Received: {data.decode('utf-8', errors='ignore')}")

# Disconnect
serial_handler.disconnect()
```

### DataProcessor API

#### Data Formatting
```python
processor = DataProcessor()

# Process raw data
raw_data = b"Hello\x01\x02World\n"
formatted = processor.process_data(raw_data)

# Format as hexadecimal
hex_data = processor.format_hex_data(raw_data)
print(f"Hex: {hex_data}")

# Format as binary
binary_data = processor.format_binary_data(raw_data)
print(f"Binary: {binary_data}")

# Apply filters
filters = {
    'min_length': 3,
    'max_length': 100,
    'contains_text': 'Hello',
    'show_only_printable': True
}
if processor.apply_filters(formatted, filters):
    print("Data passed filters")
```

---

## ⚙️ Configuration Guide

### GUI Configuration
The GUI stores settings in the application's settings dictionary:

```python
settings = {
    'auto_save': False,           # Enable automatic log saving
    'auto_save_interval': 300,    # Auto-save interval (seconds)
    'max_display_lines': 1000,    # Maximum lines in display buffer
    'highlight_sent': True,       # Highlight sent data in green
    'highlight_received': True,   # Highlight received data in blue
    'show_data_direction': True   # Show TX/RX indicators
}
```

### CLI Configuration File
**Location**: `~/.serialmonitor_config.json`

```json
{
    "default_port": "COM3",       // Default serial port
    "default_baud": "115200",     // Default baud rate
    "default_timeout": 30,        // Connection timeout (seconds)
    "auto_timestamp": true,       // Add timestamps to output
    "preferred_format": "text",   // Default display format
    "log_level": "info",         // Logging level
    "history_size": 100          // Number of commands to remember
}
```

### Data Filtering Configuration
```python
data_filters = {
    'min_length': 0,              # Minimum message length
    'max_length': 1000,          # Maximum message length
    'contains_text': '',         # Must contain this text
    'exclude_text': '',          # Must not contain this text
    'show_only_printable': False # Show only printable characters
}
```

---

## 👨‍💻 Development Guide

### Setting Up Development Environment
```bash
# Clone or download the project
cd SerialMonitor

# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run in development mode
serialmonitor      # GUI mode
serialmonitor list       # CLI mode
```

### Project Structure Guidelines
Following the established clean architecture:

```
SerialMonitor/
├── main.py                    # Entry point - keep simple
├── serialmonitor_cli.py       # CLI implementation
├── src/                       # Source code only
│   ├── gui_application.py     # Consolidated GUI
│   ├── core/                  # Business logic
│   │   └── serial_handler.py
│   ├── utils/                 # Utilities and helpers
│   │   ├── data_processor.py
│   │   └── error_handler.py
│   ├── config/                # Configuration
│   │   └── settings.py
│   └── ui/                    # UI components
│       └── vscode_theme.py
├── icons/                     # Application icons
└── docs/                      # Documentation files
```

### Code Style Guidelines
1. **Python PEP 8**: Follow standard Python style guidelines
2. **Type Hints**: Use type hints for all function parameters and returns
3. **Docstrings**: Comprehensive docstrings for all classes and methods
4. **Error Handling**: Always handle exceptions gracefully
5. **Logging**: Use proper logging instead of print statements
6. **Constants**: Define constants in settings.py

### Testing Guidelines
```python
# Manual testing checklist
def test_serial_connection():
    """Test serial port connection functionality."""
    handler = SerialHandler()
    
    # Test port enumeration
    ports = handler.get_available_ports()
    assert len(ports) >= 0
    
    # Test connection (requires available port)
    if ports:
        result = handler.connect(ports[0].device, 115200)
        assert isinstance(result, bool)
        
        if result:
            handler.disconnect()

def test_data_processing():
    """Test data processing functionality."""
    processor = DataProcessor()
    
    # Test text processing
    result = processor.process_data(b"Hello World")
    assert "Hello World" in result
    
    # Test hex formatting
    hex_result = processor.format_hex_data(b"\x01\x02\x03")
    assert "01 02 03" in hex_result
```

### Adding New Features
1. **Plan the Architecture**: Determine which module the feature belongs in
2. **Update Settings**: Add any new configuration options to settings.py
3. **Implement Core Logic**: Add business logic to appropriate core modules
4. **Update GUI**: Add UI elements if needed in gui_application.py
5. **Update CLI**: Add CLI commands if needed in serialmonitor_cli.py
6. **Test Thoroughly**: Test all paths and error conditions
7. **Update Documentation**: Update relevant documentation files

---

## 🚀 Deployment Guide

### Building Executables

#### 1. Standard Build (Recommended)
```bash
# Run the main build script
EXE_Builder.bat

# This creates:
# - dist/SerialMonitor/SerialMonitor.exe (GUI application)
# - dist/serialmonitor.exe (CLI application)
```

#### 2. Lightweight Build
```bash
# Run lightweight build
Build_Lightweight.bat

# Creates smaller distribution with excluded unused modules
```

#### 3. Advanced Build System
```bash
# Interactive build system
python advanced_builder.py

# Choose from:
# 1. Distributed build (separate DLLs)
# 2. Lightweight build (minimal size)
# 3. Portable build (maximum compatibility)
```

### Distribution Package Structure
```
SerialMonitor_Distribution/
├── SerialMonitor.exe          # Main GUI executable
├── Qt5Core.dll               # Qt framework core
├── Qt5Gui.dll                # Qt GUI components
├── Qt5Widgets.dll            # Qt widget system
├── python39.dll              # Python runtime
├── _internal/                # Python modules and dependencies
│   ├── PyQt5/
│   ├── serial/
│   └── ...
├── icons/                    # Application icons
│   ├── connect.png
│   ├── disconnect.png
│   └── ...
└── src/                      # Source modules (if included)
```

### System Requirements for Distribution
- **Windows 10/11**: Primary target platform
- **Memory**: 100MB RAM minimum
- **Storage**: 150MB disk space
- **Permissions**: Standard user permissions (no admin required)
- **Dependencies**: None - all included in distribution

### Installation Instructions for End Users
1. **Extract Distribution**: Unzip the distribution package
2. **Run Application**: Double-click `SerialMonitor.exe`
3. **No Installation Required**: Portable application
4. **CLI Access**: Add folder to PATH for CLI usage

### InnoSetup Integration
For creating professional installers using InnoSetup compiler:

```ini
; SerialMonitor.iss - InnoSetup Script
[Setup]
AppName=Serial Monitor Professional Edition
AppVersion=2.0
AppPublisher=Serial Monitor Team
AppPublisherURL=https://github.com/yourorg/serialmonitor
DefaultDirName={autopf}\SerialMonitor
DefaultGroupName=Serial Monitor
UninstallDisplayIcon={app}\SerialMonitor.exe
Compression=lzma2
SolidCompression=yes
OutputDir=dist
OutputBaseFilename=SerialMonitor_Setup

[Files]
Source: "dist\SerialMonitor\*"; DestDir: "{app}"; Flags: recursesubdirs

[Icons]
Name: "{group}\Serial Monitor"; Filename: "{app}\SerialMonitor.exe"
Name: "{group}\Uninstall Serial Monitor"; Filename: "{uninstallexe}"
Name: "{autodesktop}\Serial Monitor"; Filename: "{app}\SerialMonitor.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop icon"; GroupDescription: "Additional icons:"

[Run]
Filename: "{app}\SerialMonitor.exe"; Description: "Launch Serial Monitor"; Flags: nowait postinstall skipifsilent
```

### Building with InnoSetup
```bash
# 1. Build the application first
EXE_Builder.bat

# 2. Compile with InnoSetup
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" SerialMonitor.iss

# 3. Result: dist/SerialMonitor_Setup.exe
```

---

## 🔧 Troubleshooting

### Common Issues and Solutions

#### 1. Application Won't Start
**Problem**: `serialmonitor` fails with import errors

**Solutions**:
```bash
# Check Python version (requires 3.7+)
python --version

# Install dependencies
pip install PyQt5 pyserial

# Check if modules are accessible
python -c "import PyQt5; print('PyQt5 OK')"
python -c "import serial; print('pyserial OK')"

# Verify path structure
python -c "import sys; print('\n'.join(sys.path))"
```

#### 2. GUI Mode Not Available
**Problem**: "PyQt5 not available, GUI mode disabled"

**Solutions**:
```bash
# Install PyQt5
pip install PyQt5

# For conda environments
conda install pyqt

# Verify installation
python -c "from PyQt5.QtWidgets import QApplication; print('GUI Available')"
```

#### 3. Serial Port Access Issues
**Problem**: "Permission denied" or "Port not accessible"

**Solutions**:
- **Windows**: Run as administrator if needed
- **Linux**: Add user to dialout group: `sudo usermod -a -G dialout $USER`
- **macOS**: Check port permissions and Security & Privacy settings
- **All platforms**: Ensure no other application is using the port

#### 4. Build Failures
**Problem**: PyInstaller build fails

**Solutions**:
```bash
# Clean build directories
rmdir /s dist build

# Update PyInstaller
pip install --upgrade pyinstaller

# Check for missing modules
python -c "import PyQt5.sip; print('sip OK')"

# Manual build with verbose output
pyinstaller --debug=all main.py
```

#### 5. Performance Issues
**Problem**: Slow performance or high memory usage

**Solutions**:
- Reduce display buffer size in settings
- Disable unnecessary logging
- Close unused tabs in GUI
- Monitor memory usage and restart if needed

#### 6. Data Display Issues
**Problem**: Garbled text or incorrect formatting

**Solutions**:
- Check baud rate settings match device
- Verify data/parity/stop bit configuration
- Try different display formats (Text/Hex/Binary)
- Check cable and connection quality

### Debug Mode
Enable debug mode for troubleshooting:

```python
# Add to main.py for debugging
import logging
logging.basicConfig(level=logging.DEBUG)

# Or set environment variable
set DEBUG=1
serialmonitor
```

### Log File Locations
- **GUI Logs**: Application folder `/logs/`
- **CLI Config**: `~/.serialmonitor_config.json`
- **CLI History**: `~/.serialmonitor_history.json`
- **Error Logs**: System temp directory

### Getting Help
1. **Check Documentation**: Review all .md files in project
2. **Check Issues**: Look for similar problems in project issues
3. **System Information**: Gather Python version, OS, error messages
4. **Minimal Example**: Create minimal reproduction case
5. **Log Files**: Collect relevant log files and error traces

---

## 📊 Performance Tuning

### GUI Optimization
```python
# Recommended settings for best performance
settings = {
    'max_display_lines': 500,     # Reduce for better performance
    'auto_save': False,           # Disable for continuous operation
    'highlight_sent': False,      # Disable for high-speed data
    'highlight_received': False,  # Disable for high-speed data
}

# Buffer management
data_filters = {
    'max_length': 500,           # Limit message length
    'show_only_printable': True, # Filter non-printable characters
}
```

### CLI Optimization
```bash
# High-performance monitoring
serialmonitor monitor --duration 3600 --output data.log --no-display

# Batch operations
serialmonitor connect --port COM3 --quiet
serialmonitor send "command" --quiet
serialmonitor disconnect --quiet
```

### Memory Management
- Monitor buffer sizes regularly
- Use appropriate display limits
- Clear logs periodically
- Restart application for long-running sessions

---

*This technical documentation provides comprehensive information for developers, system administrators, and advanced users working with the Serial Monitor Professional Edition.*
