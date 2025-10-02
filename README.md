# 🚀 Serial Monitor - Professional Edition

**Advanced serial communication tool with comprehensive GUI, multiple themes, and professional interface.**

![Version](https://img.shields.io/badge/version-2.1-blue)
![Python](https://img.shields.io/badge/python-3.7+-green)
![License](https://img.shields.io/badge/license-MIT-blue)

## 📋 Table of Contents
- [Overview](#overview)
- [Key Features](#key-features)
- [Themes](#themes)
- [Installation](#installation)
- [Usage](#usage)
- [Building](#building)
- [Documentation](#documentation)
- [License](#license)

## 🎯 Overview

Serial Monitor Professional Edition is an advanced serial communication tool designed for developers, engineers, and hobbyists who need to communicate with serial devices such as microcontrollers, sensors, and other embedded systems. 

The application has been completely transformed into a GUI-only professional tool with multiple theme options, single instance restriction, and optimized performance.

## ✨ Key Features

### 🎨 **Multiple Professional Themes**
- Light Green Theme (default)
- Purple Theme
- Green & Yellow Theme
- Dark Theme
- Theme selection from View menu

### 💻 **Comprehensive GUI Interface**
- **Tabbed Layout**: Multiple views for different functionalities
- **Connection Management**: Port selection, baud rates, advanced settings
- **Real-time Monitoring**: Live data display with formatting options
- **Data Transmission**: Send text, hex, or binary data
- **Statistics Display**: Real-time connection and data statistics
- **Logging**: Automatic data logging and export capabilities

### 🛡️ **Robust Functionality**
- **Single Instance**: Application opens only once for better resource management
- **Auto-reconnect**: Automatic reconnection on disconnect
- **Buffer Management**: Configurable display buffer sizes
- **Data Filtering**: Options to filter displayed data
- **Timestamp Support**: Optional timestamp display for logging

### ⚡ **Performance Optimized**
- **Efficient Data Handling**: Optimized serial data processing
- **Memory Management**: Configurable buffer sizes
- **Responsive UI**: Non-blocking interface with separate processing threads
- **Fast Startup**: Optimized application launch time

## 🎨 Themes

The application includes four professional themes that can be selected from the View → Theme menu:

1. **Light Green Theme**: Clean, professional light theme with mint green accents
2. **Purple Theme**: Elegant purple-based theme for a different visual experience
3. **Green & Yellow Theme**: Vibrant theme combining green and yellow colors
4. **Dark Theme**: Dark interface for low-light environments and reduced eye strain

## 🚦 Installation

### Requirements
- Windows 7 or later
- Python 3.7+ (for development)
- PyQt5
- pyserial

### For End Users (Pre-built)
1. Download the pre-built application from the releases page
2. Extract the `SerialMonitor` folder to your desired location
3. Run `SerialMonitor.exe`
4. No installation required!

### For Developers
```bash
# Clone the repository
git clone <repository-url>
cd SerialMonitor

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## 📊 Usage

### Starting the Application
Simply run `SerialMonitor.exe` to start the application. The GUI will open with all functionality accessible through the intuitive interface.

### Connecting to a Device
1. Select the appropriate serial port from the dropdown
2. Set the baud rate and other connection parameters
3. Click the "Connect" button
4. The status will change to "Connected" when successful

### Sending Data
1. Enter text in the send field at the bottom of the control panel
2. Select the appropriate format (Text, Hex, Binary)
3. Choose line ending if needed
4. Click "Send" or press Enter

### Theme Selection
1. Go to View → Theme menu
2. Select your preferred theme
3. The interface will immediately update to the selected theme

## 🏗️ Building

### Creating Executable Distribution
```bash
# Run the build script
python build_executable.py
```

This will create a distributable folder at `dist/SerialMonitor/` containing:
- `SerialMonitor.exe` - Main executable
- `_internal/` - All dependencies and resources
- No additional installation required

### Deployment
1. Copy the entire `dist/SerialMonitor` folder to the target system
2. Run `SerialMonitor.exe`
3. The application will run without any additional installation

## 📚 Documentation

Comprehensive documentation is available:

- [FUNCTIONAL_ANALYSIS.md](FUNCTIONAL_ANALYSIS.md) - Detailed feature and functionality analysis
- [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md) - Technical implementation details
- [PROJECT_COMPLETION_SUMMARY.md](PROJECT_COMPLETION_SUMMARY.md) - Project completion and summary

## 📝 License

MIT License - Feel free to use and modify!

## 🤝 Contributing

Contributions are welcome! The modular structure makes it easy to:
- Add new features
- Fix bugs
- Improve UI
- Add new themes
- Enhance documentation

## 🆘 Support

For issues, questions, or feature requests, please:
1. Check the documentation files
2. Review existing issues
3. Create a new issue with detailed information

---

**Professional Serial Monitor - Making serial communication beautiful and reliable! 🎯**