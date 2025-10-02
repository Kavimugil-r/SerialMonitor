"""
Configuration constants and settings for Serial Monitor application.
"""

# Application Constants
APP_NAME = "Serial Monitor"
APP_VERSION = "2.0"
APP_ICON = "SerialMonitor.ico"  # Icon in root directory

# Default Window Settings
DEFAULT_WINDOW_WIDTH = 800
DEFAULT_WINDOW_HEIGHT = 600
DEFAULT_WINDOW_X = 100
DEFAULT_WINDOW_Y = 100

# Serial Communication Settings (optimized for microcontrollers)
DEFAULT_BAUD_RATES = [
    "9600",    # Arduino default
    "19200",   # Basic communication
    "38400",   # STM32 common
    "57600",   # Intermediate
    "74880",   # ESP8266 boot
    "115200",  # Most common for development
    "230400",  # High speed
    "460800",  # Very high speed  
    "921600"   # ESP32 maximum
]
DEFAULT_BAUD_RATE = "115200"  # Best for most microcontrollers
SERIAL_TIMEOUT = 0.05
SERIAL_READ_INTERVAL = 50  # milliseconds

# UI Settings
FONT_FAMILY = "Courier New"
STATUS_MESSAGE_TIMEOUT = 3000  # milliseconds

# Line Ending Options
LINE_ENDINGS = {
    "None": "",
    "\\n": "\n",
    "\\r": "\r", 
    "\\r\\n": "\r\n"
}

# File Extensions
LOG_FILE_EXTENSIONS = "Text Files (*.txt);;All Files (*)"

# Display Settings
TIMESTAMP_FORMAT = "%H:%M:%S.%f"
TIMESTAMP_PRECISION = -3  # Show milliseconds