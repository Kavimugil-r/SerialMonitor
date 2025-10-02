# Serial Monitor Professional Edition - User Guide

This document explains all the functionalities and features of the Serial Monitor application.

## Table of Contents
1. [Main Interface Overview](#main-interface-overview)
2. [Connection Controls](#connection-controls)
3. [Display Options](#display-options)
4. [Transmission Controls](#transmission-controls)
5. [Statistics Panel](#statistics-panel)
6. [Understanding Display Symbols](#understanding-display-symbols)
7. [Themes](#themes)

## Main Interface Overview

The Serial Monitor application is divided into two main sections:
- **Left Control Panel**: Contains all configuration and control options
- **Right Display Area**: Shows received and sent data in tabbed format

## Connection Controls

### Port Selection
- **Port Dropdown**: Select the serial port your device is connected to
- **Refresh Button**: Updates the list of available serial ports
- **Port Information**: Shows details about the selected port

### Connection Parameters
- **Baud Rate**: Communication speed (e.g., 9600, 115200)
- **Data Bits**: Number of data bits (5, 6, 7, or 8)
- **Parity**: Error checking method (None, Even, Odd, Mark, Space)
- **Stop Bits**: Number of stop bits (1, 1.5, or 2)
- **RTS Checkbox**: Request To Send control signal
- **DTR Checkbox**: Data Terminal Ready control signal
- **Connect/Disconnect Button**: Establishes or terminates connection
- **Auto-reconnect Checkbox**: Automatically reconnects if connection is lost

## Display Options

### Display Mode
- **Text**: Shows data as readable text
- **Hex**: Shows data in hexadecimal format
- **Mixed**: Shows both text and hex representations
- **Binary**: Shows data in binary format

### Checkbox Functions
- **Show timestamps**: Adds timestamp information to each received message
  - When checked: `[12:34:56.789] << Hello World`
  - When unchecked: `<< Hello World`
  
- **Show line numbers**: Displays line numbers for each message (future feature)
- **Auto-scroll**: Automatically scrolls to show the latest messages
  - When checked: Display automatically moves to show new data
  - When unchecked: Display stays at current position, new data appears above view

### Buffer Settings
- **Buffer Size**: Maximum number of lines to keep in display (100-10000 lines)

## Transmission Controls

### Send Area
- **Text Input**: Enter text to send to your device
- **Format Dropdown**: Choose how to send the data
  - **Text**: Sends as plain text
  - **Hex**: Sends hexadecimal values (enter as space-separated hex pairs like "48 65 6C 6C 6F")
  - **Binary**: Sends binary values (enter as binary string like "01001000")

### Line Ending Options
- **None**: No line ending characters added
- **LF (\n)**: Adds Line Feed character (0x0A)
- **CR (\r)**: Adds Carriage Return character (0x0D)
- **CRLF (\r\n)**: Adds both Carriage Return and Line Feed characters

### Quick Send Buttons
- **AT**: Sends "AT\r\n" command (common for modems and wireless modules)
- **Help**: Sends "help\n" command
- **Reset**: Sends "reset\n" command
- **Status**: Sends "status\n" command

## Statistics Panel

Shows real-time communication statistics:
- **Connection Time**: How long the connection has been active
- **RX Bytes**: Number of bytes received
- **TX Bytes**: Number of bytes sent
- **RX Messages**: Number of received messages
- **TX Messages**: Number of sent messages
- **Data Rate**: Current data transfer rate in bytes per second
- **Reset Statistics Button**: Resets all counters to zero

## Quick Actions Panel

- **Clear Display**: Clears all text from the display area
- **Save Log**: Saves the current log to a text file
- **Export Data**: Exports data in CSV, JSON, or Text format
- **Test Display**: (Debug feature) Sends a test message to verify display functionality

## Understanding Display Symbols

### Direction Indicators
The symbols `<<` and `>>` indicate the direction of data flow:

- **`<<`**: Data received FROM your device/board
  - Example: `[12:34:56.789] << Hello World`
  - This means your device sent "Hello World" to the computer
  
- **`>>`**: Data sent TO your device/board
  - Example: `[12:34:57.123] >> AT+RESET`
  - This means the computer sent "AT+RESET" to your device

### Why `<<` is Used
The `<<` symbol is a common convention in serial monitoring tools to visually distinguish incoming data from outgoing data. It creates a clear visual flow:
```
<< Received data from device
>> Sent data to device
<< Another received message
>> Another sent message
```

### Customizing Display
If you prefer not to see these symbols:
1. Currently there's no built-in option to hide them
2. You can request this feature for future versions
3. The symbols help distinguish between sent and received data, which is important for debugging

## Themes

The application supports multiple visual themes:
- **Light Green**: Default theme with green accents
- **Purple**: Purple color scheme
- **Green & Yellow**: Green with yellow highlights
- **Dark**: Dark theme for low-light environments
- **Theme less**: Minimal styling using system defaults

To change themes:
1. Click on the "View" menu
2. Select "Theme"
3. Choose your preferred theme from the submenu

## Menu Options

### File Menu
- **New Session**: Clears all data and starts fresh
- **Save Log**: Saves the log display to a file
- **Export Data**: Exports data in various formats
- **Exit**: Closes the application

### Connection Menu
- **Connect**: Establishes connection to selected port
- **Reconnect**: Disconnects and reconnects to the same port
- **Auto-Reconnect**: Enables/disables automatic reconnection

### Tools Menu
- **Clear Display**: Clears the main display area
- **Settings**: Opens configuration dialog (future feature)

### View Menu
- **Theme**: Allows selection of visual themes

## Tips and Best Practices

1. **Connection Issues**: 
   - Ensure correct baud rate matches your device
   - Check that no other application is using the serial port
   - Verify cable connections

2. **Data Visibility**:
   - If data appears garbled, check baud rate settings
   - Use "Text" display mode for readable text
   - Use "Hex" mode for binary or non-printable data

3. **Performance**:
   - Adjust buffer size based on your needs (larger buffers use more memory)
   - Use auto-scroll for real-time monitoring
   - Disable timestamps if not needed to reduce clutter

4. **Debugging**:
   - Use the log tab to see application messages
   - Check statistics to verify data flow
   - Use quick send buttons for common commands

## Troubleshooting

### No Data Displayed
1. Check connection status (should show "Connected")
2. Verify baud rate matches your device
3. Check if data is appearing in the "Raw Data" tab
4. Look at the log for error messages

### Garbled Text
1. Wrong baud rate setting
2. Incorrect parity/stop bits configuration
3. Try "Hex" display mode to see raw data

### Connection Failures
1. Ensure device is properly connected
2. Check if another application is using the port
3. Try refreshing the port list
4. Verify device drivers are installed