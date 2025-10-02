#!/usr/bin/env python3
"""
GUI Application - Advanced Serial Monitor
Main GUI implementation with comprehensive features and 7pt fonts.
"""

import sys
import os
import json
import time
import threading
from datetime import datetime
from pathlib import Path

from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                            QWidget, QTextEdit, QStatusBar, QGroupBox, QFrame, 
                            QLabel, QPushButton, QComboBox, QLineEdit, QCheckBox,
                            QToolBar, QSpinBox, QSlider, QTabWidget, QSplitter,
                            QFileDialog, QMessageBox, QProgressBar, QTableWidget,
                            QTableWidgetItem, QHeaderView, QTextBrowser, QScrollArea,
                            QGridLayout, QLCDNumber, QMenuBar, QMenu, QAction,
                            QDialog, QDialogButtonBox, QFormLayout, QRadioButton,
                            QButtonGroup, QPlainTextEdit)
from PyQt5.QtCore import QTimer, Qt, pyqtSignal, QThread, QMutex
from PyQt5.QtGui import QIcon, QFont, QPixmap, QTextCursor, QColor

# Import working modules
from .ui.vscode_theme import LightGreenTheme
from .core.serial_handler import SerialHandler
from .utils.data_processor import DataProcessor
from .config.settings import (APP_NAME, DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT,
                            DEFAULT_BAUD_RATES, DEFAULT_BAUD_RATE, SERIAL_READ_INTERVAL)


class SerialMonitorGUI(QMainWindow):
    """Advanced Serial Monitor GUI with comprehensive features and fixed 7pt font."""
    
    def __init__(self):
        super().__init__()
        
        # Core components
        self.serial_handler = SerialHandler()
        self.data_processor = DataProcessor()
        
        # Application state
        self.received_data_log = []
        self.sent_data_log = []
        self.connection_stats = {
            'bytes_received': 0,
            'bytes_sent': 0,
            'messages_received': 0,
            'messages_sent': 0,
            'connection_time': 0,
            'last_activity': None
        }
        
        # Configuration
        self.auto_reconnect = False
        self.data_filters = {
            'min_length': 0,
            'max_length': 1000,
            'contains_text': '',
            'exclude_text': '',
            'show_only_printable': False
        }
        
        self.settings = {
            'auto_save': False,
            'auto_save_interval': 300,
            'max_display_lines': 1000,
            'highlight_sent': True,
            'highlight_received': True,
            'show_data_direction': True
        }
        
        # Initialize UI
        self._setup_window()
        self._setup_menu()
        self._setup_ui()
        self._setup_timers()
        
        # Initialize state
        self._refresh_ports()
        self._update_statistics_display()
        
    def _setup_window(self):
        """Configure main window properties."""
        self.setWindowTitle("Serial Monitor - Professional Edition")
        self.setGeometry(50, 50, 1200, 800)
        
        # Set readable font for entire application
        font = QFont()
        font.setPointSize(10)  # Increased from 9pt to 10pt for better readability
        self.setFont(font)
        
        # Set window icon
        self.setWindowIcon(self.style().standardIcon(self.style().SP_ComputerIcon))
    
    def _setup_menu(self):
        """Create application menu system."""
        menubar = self.menuBar()
        
        # File Menu
        file_menu = menubar.addMenu('File')
        
        new_session_action = QAction('New Session', self)
        new_session_action.setShortcut('Ctrl+N')
        new_session_action.triggered.connect(self._new_session)
        file_menu.addAction(new_session_action)
        
        file_menu.addSeparator()
        
        save_log_action = QAction('Save Log...', self)
        save_log_action.setShortcut('Ctrl+S')
        save_log_action.triggered.connect(self._save_log)
        file_menu.addAction(save_log_action)
        
        export_data_action = QAction('Export Data...', self)
        export_data_action.setShortcut('Ctrl+E')
        export_data_action.triggered.connect(self._export_data)
        file_menu.addAction(export_data_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction('Exit', self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Connection Menu
        conn_menu = menubar.addMenu('Connection')
        
        connect_action = QAction('Connect', self)
        connect_action.setShortcut('F5')
        connect_action.triggered.connect(self._toggle_connection)
        conn_menu.addAction(connect_action)
        
        reconnect_action = QAction('Reconnect', self)
        reconnect_action.setShortcut('F6')
        reconnect_action.triggered.connect(self._reconnect)
        conn_menu.addAction(reconnect_action)
        
        conn_menu.addSeparator()
        
        auto_reconnect_action = QAction('Auto-Reconnect', self)
        auto_reconnect_action.setCheckable(True)
        auto_reconnect_action.triggered.connect(self._toggle_auto_reconnect)
        conn_menu.addAction(auto_reconnect_action)
        
        # Tools Menu
        tools_menu = menubar.addMenu('Tools')
        
        clear_action = QAction('Clear Display', self)
        clear_action.setShortcut('Ctrl+L')
        clear_action.triggered.connect(self._clear_display)
        tools_menu.addAction(clear_action)
        
        settings_action = QAction('Settings...', self)
        settings_action.triggered.connect(self._show_settings_dialog)
        tools_menu.addAction(settings_action)
        
        # View Menu
        view_menu = menubar.addMenu('View')
        
        # Theme submenu
        theme_menu = view_menu.addMenu('Theme')
        
        # Add theme options
        from .ui.vscode_theme import THEMES
        self.theme_actions = {}
        for theme_name in THEMES.keys():
            action = QAction(theme_name, self)
            action.setCheckable(True)
            action.triggered.connect(lambda checked, name=theme_name: self._change_theme(name))
            theme_menu.addAction(action)
            self.theme_actions[theme_name] = action
        
        # Set default theme as checked
        if "Light Green" in self.theme_actions:
            self.theme_actions["Light Green"].setChecked(True)

    def _setup_ui(self):
        """Setup the user interface with tabbed layout."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main horizontal splitter
        main_splitter = QSplitter(Qt.Horizontal)
        main_layout = QVBoxLayout(central_widget)
        main_layout.addWidget(main_splitter)
        
        # Left control panel
        self._create_control_panel(main_splitter)
        
        # Right tabbed display
        self._create_tabbed_display(main_splitter)
        
        # Set splitter proportions (control panel : display area)
        main_splitter.setSizes([350, 850])
        
        # Status bar
        self._create_status_bar()
    
    def _create_control_panel(self, parent_splitter):
        """Create the left control panel with all controls."""
        control_frame = QFrame()
        control_frame.setFrameStyle(QFrame.StyledPanel)
        control_frame.setMinimumWidth(350)
        control_frame.setMaximumWidth(400)
        
        # Scroll area for controls
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setWidget(control_frame)
        
        control_layout = QVBoxLayout(control_frame)
        
        # Connection controls
        self._create_connection_controls(control_layout)
        
        # Display options
        self._create_display_controls(control_layout)
        
        # Transmission controls
        self._create_transmission_controls(control_layout)
        
        # Statistics display
        self._create_statistics_display(control_layout)
        
        # Quick actions
        self._create_quick_actions(control_layout)
        
        control_layout.addStretch()
        parent_splitter.addWidget(scroll_area)
    
    def _create_connection_controls(self, parent_layout):
        """Create connection control group."""
        conn_group = QGroupBox("Connection")
        conn_layout = QVBoxLayout(conn_group)
        
        # Port selection
        port_layout = QHBoxLayout()
        port_layout.addWidget(QLabel("Port:"))
        self.port_combo = QComboBox()
        self.port_combo.setMinimumWidth(150)  # Increased width
        port_layout.addWidget(self.port_combo)
        
        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.setMaximumWidth(100)  # Increased width
        self.refresh_btn.clicked.connect(self._refresh_ports)
        port_layout.addWidget(self.refresh_btn)
        conn_layout.addLayout(port_layout)
        
        # Port information
        self.port_info_label = QLabel("No port selected")
        self.port_info_label.setStyleSheet("color: gray; font-size: 9pt;")
        self.port_info_label.setWordWrap(True)
        conn_layout.addWidget(self.port_info_label)
        
        # Baud rate
        baud_layout = QHBoxLayout()
        baud_layout.addWidget(QLabel("Baud:"))
        self.baud_combo = QComboBox()
        self.baud_combo.addItems(DEFAULT_BAUD_RATES)
        self.baud_combo.setCurrentText(DEFAULT_BAUD_RATE)
        self.baud_combo.setEditable(True)
        baud_layout.addWidget(self.baud_combo)
        conn_layout.addLayout(baud_layout)
        
        # Advanced settings
        advanced_layout = QGridLayout()
        
        advanced_layout.addWidget(QLabel("Data bits:"), 0, 0)
        self.databits_combo = QComboBox()
        self.databits_combo.addItems(["5", "6", "7", "8"])
        self.databits_combo.setCurrentText("8")
        advanced_layout.addWidget(self.databits_combo, 0, 1)
        
        advanced_layout.addWidget(QLabel("Parity:"), 1, 0)
        self.parity_combo = QComboBox()
        self.parity_combo.addItems(["None", "Even", "Odd", "Mark", "Space"])
        advanced_layout.addWidget(self.parity_combo, 1, 1)
        
        advanced_layout.addWidget(QLabel("Stop bits:"), 2, 0)
        self.stopbits_combo = QComboBox()
        self.stopbits_combo.addItems(["1", "1.5", "2"])
        advanced_layout.addWidget(self.stopbits_combo, 2, 1)
        
        conn_layout.addLayout(advanced_layout)
        
        # Flow control
        flow_layout = QHBoxLayout()
        self.rts_checkbox = QCheckBox("RTS")
        self.dtr_checkbox = QCheckBox("DTR")
        flow_layout.addWidget(self.rts_checkbox)
        flow_layout.addWidget(self.dtr_checkbox)
        conn_layout.addLayout(flow_layout)
        
        # Connect button
        self.connect_btn = QPushButton("Connect")
        self.connect_btn.setMinimumHeight(35)  # Increased height
        self.connect_btn.clicked.connect(self._toggle_connection)
        conn_layout.addWidget(self.connect_btn)
        
        # Status
        self.status_label = QLabel("Disconnected")
        self.status_label.setStyleSheet("color: red; font-weight: bold; font-size: 11pt;")  # Improved styling
        conn_layout.addWidget(self.status_label)
        
        # Auto-reconnect
        self.auto_reconnect_checkbox = QCheckBox("Auto-reconnect on disconnect")
        self.auto_reconnect_checkbox.toggled.connect(self._toggle_auto_reconnect)
        conn_layout.addWidget(self.auto_reconnect_checkbox)
        
        parent_layout.addWidget(conn_group)
    
    def _create_display_controls(self, parent_layout):
        """Create display control group."""
        display_group = QGroupBox("Display Options")
        display_layout = QVBoxLayout(display_group)
        
        # Display mode
        mode_layout = QHBoxLayout()
        mode_layout.addWidget(QLabel("Mode:"))
        self.display_mode_combo = QComboBox()
        self.display_mode_combo.addItems(["Text", "Hex", "Mixed", "Binary"])
        self.display_mode_combo.setCurrentText("Text")  # Set default to Text
        mode_layout.addWidget(self.display_mode_combo)
        display_layout.addLayout(mode_layout)
        
        # Format options
        self.timestamp_checkbox = QCheckBox("Show timestamps")
        self.timestamp_checkbox.setChecked(True)
        display_layout.addWidget(self.timestamp_checkbox)
        
        self.line_numbers_checkbox = QCheckBox("Show line numbers")
        display_layout.addWidget(self.line_numbers_checkbox)
        
        self.auto_scroll_checkbox = QCheckBox("Auto-scroll")
        self.auto_scroll_checkbox.setChecked(True)
        display_layout.addWidget(self.auto_scroll_checkbox)
        
        # NEW: Option to hide direction indicators
        self.direction_indicators_checkbox = QCheckBox("Show direction indicators (<< >>)")
        self.direction_indicators_checkbox.setChecked(True)
        display_layout.addWidget(self.direction_indicators_checkbox)
        
        # Buffer settings
        buffer_layout = QHBoxLayout()
        buffer_layout.addWidget(QLabel("Buffer:"))
        self.buffer_size_spin = QSpinBox()
        self.buffer_size_spin.setRange(100, 10000)
        self.buffer_size_spin.setValue(1000)
        self.buffer_size_spin.setSuffix(" lines")
        buffer_layout.addWidget(self.buffer_size_spin)
        display_layout.addLayout(buffer_layout)
        
        parent_layout.addWidget(display_group)
    
    def _create_transmission_controls(self, parent_layout):
        """Create transmission control group."""
        tx_group = QGroupBox("Transmission")
        tx_layout = QVBoxLayout(tx_group)
        
        # Send text area
        self.send_text = QLineEdit()
        self.send_text.setPlaceholderText("Enter text to send...")
        self.send_text.returnPressed.connect(self._send_data)
        tx_layout.addWidget(self.send_text)
        
        # Send format options
        format_layout = QHBoxLayout()
        format_layout.addWidget(QLabel("Format:"))
        self.send_format_combo = QComboBox()
        self.send_format_combo.addItems(["Text", "Hex", "Binary"])
        format_layout.addWidget(self.send_format_combo)
        
        self.send_btn = QPushButton("Send")
        self.send_btn.clicked.connect(self._send_data)
        format_layout.addWidget(self.send_btn)
        tx_layout.addLayout(format_layout)
        
        # Line ending options
        ending_layout = QHBoxLayout()
        ending_layout.addWidget(QLabel("Line ending:"))
        self.line_ending_combo = QComboBox()
        self.line_ending_combo.addItems(["None", "LF (\\n)", "CR (\\r)", "CRLF (\\r\\n)"])
        self.line_ending_combo.setCurrentText("LF (\\n)")
        ending_layout.addWidget(self.line_ending_combo)
        tx_layout.addLayout(ending_layout)
        
        # Quick send buttons
        quick_layout = QGridLayout()
        
        # Common commands
        commands = [("AT", "AT\r\n"), ("Help", "help\n"), ("Reset", "reset\n"), ("Status", "status\n")]
        for i, (label, cmd) in enumerate(commands):
            btn = QPushButton(label)
            # Fix the lambda function issue by using default parameter
            btn.clicked.connect(lambda checked, c=cmd: self._send_quick_command(c))
            quick_layout.addWidget(btn, i // 2, i % 2)
        
        tx_layout.addLayout(quick_layout)
        
        parent_layout.addWidget(tx_group)
    
    def _create_statistics_display(self, parent_layout):
        """Create statistics display group."""
        stats_group = QGroupBox("Statistics")
        stats_layout = QVBoxLayout(stats_group)
        
        # Connection time
        self.connection_time_label = QLabel("Connection: --:--:--")
        stats_layout.addWidget(self.connection_time_label)
        
        # Data counters
        self.bytes_rx_label = QLabel("RX: 0 bytes")
        self.bytes_tx_label = QLabel("TX: 0 bytes")
        self.messages_rx_label = QLabel("RX msgs: 0")
        self.messages_tx_label = QLabel("TX msgs: 0")
        
        stats_layout.addWidget(self.bytes_rx_label)
        stats_layout.addWidget(self.bytes_tx_label)
        stats_layout.addWidget(self.messages_rx_label)
        stats_layout.addWidget(self.messages_tx_label)
        
        # Data rate
        self.data_rate_label = QLabel("Rate: 0 B/s")
        stats_layout.addWidget(self.data_rate_label)
        
        # Reset button
        reset_stats_btn = QPushButton("Reset Statistics")
        reset_stats_btn.clicked.connect(self._reset_statistics)
        stats_layout.addWidget(reset_stats_btn)
        
        parent_layout.addWidget(stats_group)
    
    def _create_quick_actions(self, parent_layout):
        """Create quick action buttons."""
        actions_group = QGroupBox("Quick Actions")
        actions_layout = QVBoxLayout(actions_group)
        
        # Clear display
        clear_btn = QPushButton("Clear Display")
        clear_btn.clicked.connect(self._clear_display)
        actions_layout.addWidget(clear_btn)
        
        # Save log
        save_btn = QPushButton("Save Log")
        save_btn.clicked.connect(self._save_log)
        actions_layout.addWidget(save_btn)
        
        # Export data
        export_btn = QPushButton("Export Data")
        export_btn.clicked.connect(self._export_data)
        actions_layout.addWidget(export_btn)
        
        # Add test display button for debugging
        test_btn = QPushButton("Test Display")
        test_btn.clicked.connect(self._test_display)
        actions_layout.addWidget(test_btn)
        
        parent_layout.addWidget(actions_group)
    
    def _test_display(self):
        """Test the display functionality with sample data."""
        try:
            timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
            test_data = "Hello, World! This is a test message."
            self._log_message("Testing display functionality...")
            self._display_data(timestamp, 'RX', test_data, test_data.encode('utf-8'))
            self._log_message("Test display completed.")
        except Exception as e:
            self._log_message(f"Test display error: {e}")
    
    def _create_tabbed_display(self, parent_splitter):
        """Create the main tabbed display area."""
        # Create tab widget
        self.tab_widget = QTabWidget()
        
        # Main display tab
        self._create_main_display_tab()
        
        # Raw data tab
        self._create_raw_data_tab()
        
        # Statistics tab
        self._create_statistics_tab()
        
        # Log tab
        self._create_log_tab()
        
        parent_splitter.addWidget(self.tab_widget)
    
    def _create_main_display_tab(self):
        """Create the main display tab."""
        main_tab = QWidget()
        main_layout = QVBoxLayout(main_tab)
        
        # Display area
        self.main_display = QTextEdit()
        self.main_display.setReadOnly(True)
        self.main_display.setFont(QFont("Consolas", 12))  # Increased font size
        main_layout.addWidget(self.main_display)
        
        self.tab_widget.addTab(main_tab, "Display")
    
    def _create_raw_data_tab(self):
        """Create the raw data tab."""
        raw_tab = QWidget()
        raw_layout = QVBoxLayout(raw_tab)
        
        # Raw data display
        self.raw_display = QTextEdit()
        self.raw_display.setReadOnly(True)
        self.raw_display.setFont(QFont("Consolas", 12))  # Increased font size
        raw_layout.addWidget(self.raw_display)
        
        self.tab_widget.addTab(raw_tab, "Raw Data")
    
    def _create_log_tab(self):
        """Create the log tab."""
        log_tab = QWidget()
        log_layout = QVBoxLayout(log_tab)
        
        # Log display
        self.log_display = QTextEdit()
        self.log_display.setReadOnly(True)
        self.log_display.setFont(QFont("Consolas", 12))  # Increased font size for consistency
        log_layout.addWidget(self.log_display)
        
        self.tab_widget.addTab(log_tab, "Log")
    
    def _create_statistics_tab(self):
        """Create the statistics tab."""
        stats_tab = QWidget()
        stats_layout = QVBoxLayout(stats_tab)
        
        # Statistics table
        self.stats_table = QTableWidget()
        self.stats_table.setColumnCount(2)
        self.stats_table.setHorizontalHeaderLabels(["Property", "Value"])
        self.stats_table.horizontalHeader().setStretchLastSection(True)
        stats_layout.addWidget(self.stats_table)
        
        self.tab_widget.addTab(stats_tab, "Statistics")
    
    def _create_status_bar(self):
        """Create enhanced status bar."""
        status_bar = self.statusBar()
        
        # Status message
        self.status_message = QLabel("Ready")
        status_bar.addWidget(self.status_message)
        
        # Connection indicator
        self.connection_indicator = QLabel("Disconnected")
        self.connection_indicator.setStyleSheet("color: red;")
        status_bar.addPermanentWidget(self.connection_indicator)
        
        # Data rate indicator
        self.rate_indicator = QLabel("0 B/s")
        status_bar.addPermanentWidget(self.rate_indicator)
    
    def _setup_timers(self):
        """Setup application timers."""
        # Data reading timer
        self.read_timer = QTimer()
        self.read_timer.timeout.connect(self._read_serial_data)
        
        # Statistics update timer
        self.stats_timer = QTimer()
        self.stats_timer.timeout.connect(self._update_statistics_display)
        self.stats_timer.start(1000)  # Update every second
        
        # Connection monitor timer
        self.connection_monitor_timer = QTimer()
        self.connection_monitor_timer.timeout.connect(self._monitor_connection)
        
        # Note: read_timer will be started when connection is established
        # Start reading timer with a faster interval for better responsiveness
        # self.read_timer.start(50)  # This line was causing the timer to start before connection
    
    # Core functionality methods
    def _refresh_ports(self):
        """Refresh available serial ports."""
        try:
            ports = self.serial_handler.get_available_ports()
            self.port_combo.clear()
            
            if ports:
                for port_info in ports:
                    # Access dictionary keys instead of attributes
                    self.port_combo.addItem(f"{port_info['device']} - {port_info['description']}")
                    
                # Update port info for selected port
                self._update_port_info()
            else:
                self.port_combo.addItem("No ports available")
                self.port_info_label.setText("No serial ports detected")
                
        except Exception as e:
            self.port_info_label.setText(f"Error refreshing ports: {e}")
    
    def _update_port_info(self):
        """Update port information display."""
        current_text = self.port_combo.currentText()
        if current_text and " - " in current_text and "No ports" not in current_text:
            port_name = current_text.split(" - ")[0]
            try:
                ports = self.serial_handler.get_available_ports()
                for port_info in ports:
                    # Access dictionary keys instead of attributes
                    if port_info['device'] == port_name:
                        info_text = f"Device: {port_info['device']}\n"
                        info_text += f"Description: {port_info['description']}\n"
                        if 'manufacturer' in port_info and port_info['manufacturer'] and port_info['manufacturer'] != 'Unknown':
                            info_text += f"Manufacturer: {port_info['manufacturer']}\n"
                        if 'serial_number' in port_info and port_info['serial_number'] and port_info['serial_number'] != 'Unknown':
                            info_text += f"Serial: {port_info['serial_number']}"
                        self.port_info_label.setText(info_text)
                        return
                # If port not found in the list
                self.port_info_label.setText("Port information not available")
            except Exception as e:
                self.port_info_label.setText(f"Error getting port info: {e}")
        else:
            self.port_info_label.setText("No port selected")
    
    def _toggle_connection(self):
        """Toggle serial connection."""
        if self.serial_handler.is_connected():
            self._disconnect()
        else:
            self._connect()
    
    def _connect(self):
        """Connect to serial port."""
        try:
            # Get connection parameters
            port_text = self.port_combo.currentText()
            if not port_text or "No ports" in port_text:
                QMessageBox.warning(self, "Warning", "Please select a valid port")
                return
            
            port = port_text.split(" - ")[0]
            baud_rate = int(self.baud_combo.currentText())
            
            # Advanced parameters
            data_bits = int(self.databits_combo.currentText())
            parity_map = {'None': 'N', 'Even': 'E', 'Odd': 'O', 'Mark': 'M', 'Space': 'S'}
            parity = parity_map[self.parity_combo.currentText()]
            stop_bits_map = {'1': 1, '1.5': 1.5, '2': 2}
            stop_bits = stop_bits_map[self.stopbits_combo.currentText()]
            
            # Connect
            success = self.serial_handler.connect(
                port=port,
                baud_rate=baud_rate,
                data_bits=data_bits,
                parity=parity,
                stop_bits=stop_bits,
                rts=self.rts_checkbox.isChecked(),
                dtr=self.dtr_checkbox.isChecked()
            )
            
            if success:
                self._on_connected()
            else:
                QMessageBox.critical(self, "Error", "Failed to connect to serial port")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Connection error: {e}")
    
    def _disconnect(self):
        """Disconnect from serial port."""
        try:
            self.serial_handler.disconnect()
            self._on_disconnected()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Disconnection error: {e}")
    
    def _on_connected(self):
        """Handle successful connection."""
        self.connect_btn.setText("Disconnect")
        self.status_label.setText("Connected")
        self.status_label.setStyleSheet("color: green; font-weight: bold;")
        self.connection_indicator.setText("Connected")
        self.connection_indicator.setStyleSheet("color: green;")
        
        # Start data reading
        self.read_timer.start(50)  # Ensure timer is started
        
        # Start connection monitoring if auto-reconnect is enabled
        if self.auto_reconnect_checkbox.isChecked():
            self.connection_monitor_timer.start(1000)
        
        # Reset connection time
        self.connection_stats['connection_time'] = time.time()
        
        self._log_message(f"Connected to {self.port_combo.currentText()}")
    
    def _on_disconnected(self):
        """Handle disconnection."""
        self.connect_btn.setText("Connect")
        self.status_label.setText("Disconnected")
        self.status_label.setStyleSheet("color: red; font-weight: bold;")
        self.connection_indicator.setText("Disconnected")
        self.connection_indicator.setStyleSheet("color: red;")
        
        # Stop timers
        self.read_timer.stop()
        self.connection_monitor_timer.stop()
        
        self._log_message("Disconnected")
    
    def _read_serial_data(self):
        """Read data from serial port."""
        try:
            if self.serial_handler.is_connected():
                # Process all available data in the queue for better performance
                data_list = self.serial_handler.get_all_received_data()
                for data in data_list:
                    if data:
                        self._process_received_data(data)
        except Exception as e:
            self._log_message(f"Read error: {e}")
    
    def _process_received_data(self, data):
        """Process received serial data."""
        try:
            # Debug: Log what we receive
            self._log_message(f"DEBUG: Received data type: {type(data)}, length: {len(data) if hasattr(data, '__len__') else 'N/A'}")
            if isinstance(data, bytes):
                self._log_message(f"DEBUG: First 50 bytes: {data[:50]}")
            else:
                self._log_message(f"DEBUG: Data content: {str(data)[:100]}")
            
            # Update statistics
            self.connection_stats['bytes_received'] += len(data)
            self.connection_stats['messages_received'] += 1
            self.connection_stats['last_activity'] = time.time()
            
            # Store in log
            timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
            log_entry = {
                'timestamp': timestamp,
                'direction': 'RX',
                'data': data,
                'raw_data': data
            }
            self.received_data_log.append(log_entry)
            
            # Process with data processor
            try:
                processed_data = self.data_processor.process_display_data(
                    data, 
                    show_hex=(self.display_mode_combo.currentText() == "Hex"),
                    show_timestamp=self.timestamp_checkbox.isChecked()
                )
                self._log_message(f"DEBUG: Processed data: {processed_data}")
            except Exception as e:
                # Fallback to raw data if processing fails
                # Ensure proper handling of bytes data
                if isinstance(data, bytes):
                    try:
                        processed_data = data.decode('utf-8')
                    except UnicodeDecodeError:
                        processed_data = repr(data)  # Show bytes representation
                else:
                    processed_data = str(data)
                self._log_message(f"Data processing warning: {e}")
                self._log_message(f"DEBUG: Fallback processed data: {processed_data}")
            
            # Display data
            self._display_data(timestamp, 'RX', processed_data, data)
            
        except Exception as e:
            self._log_message(f"Data processing error: {e}")
    
    def _display_data(self, timestamp, direction, processed_data, raw_data):
        """Display data in the appropriate tabs with maximum visibility."""
        try:
            # Ensure we have valid data to display
            if processed_data is None:
                processed_data = ""
            
            # Convert processed_data to string if needed
            if isinstance(processed_data, bytes):
                try:
                    processed_data_str = processed_data.decode('utf-8')
                except UnicodeDecodeError:
                    processed_data_str = processed_data.decode('latin-1', errors='replace')
            else:
                processed_data_str = str(processed_data)
            
            # Build display text based on user preferences
            display_parts = []
            
            # Add timestamp if enabled
            if self.timestamp_checkbox.isChecked():
                display_parts.append(f"[{timestamp}]")
            
            # Add direction indicator if enabled
            if self.direction_indicators_checkbox.isChecked():
                if direction == 'RX':
                    display_parts.append(f"<< {processed_data_str}")
                else:
                    display_parts.append(f">> {processed_data_str}")
            else:
                # Show only the data without direction indicators
                display_parts.append(processed_data_str)
            
            # Join all parts with spaces (not newlines)
            display_text = " ".join(display_parts)
            
            # Ensure display_text is not empty
            if not display_text.strip():
                display_text = "[Empty message]"
            
            # Method 1: Use plain text insertion (most reliable)
            try:
                self.main_display.moveCursor(QTextCursor.End)
                self.main_display.insertPlainText(display_text + "\n")
            except Exception as e1:
                # Method 2: Fallback to append if insertion fails
                try:
                    self.main_display.append(display_text)
                except Exception as e2:
                    # Method 3: Direct text replacement as last resort
                    current = self.main_display.toPlainText()
                    self.main_display.setPlainText(current + "\n" + display_text)
            
            # Ensure visibility by scrolling to bottom if auto-scroll is enabled
            if self.auto_scroll_checkbox.isChecked():
                try:
                    self.main_display.moveCursor(QTextCursor.End)
                    self.main_display.ensureCursorVisible()
                    vbar = self.main_display.verticalScrollBar()
                    if vbar:
                        vbar.setValue(vbar.maximum())
                except Exception:
                    pass  # Ignore scroll errors
            
            # Also display in raw data tab
            try:
                self.raw_display.moveCursor(QTextCursor.End)
                if isinstance(raw_data, bytes):
                    raw_text = f"[{timestamp}] {direction}: {raw_data.hex()}\n"
                else:
                    raw_text = f"[{timestamp}] {direction}: {str(raw_data)}\n"
                self.raw_display.insertPlainText(raw_text)
                
                # Scroll raw display if auto-scroll enabled
                if self.auto_scroll_checkbox.isChecked():
                    self.raw_display.moveCursor(QTextCursor.End)
                    self.raw_display.ensureCursorVisible()
                    vbar = self.raw_display.verticalScrollBar()
                    if vbar:
                        vbar.setValue(vbar.maximum())
            except Exception:
                pass  # Ignore raw display errors
            
            # Manage buffer size to prevent memory issues
            self._manage_display_buffer()
            
        except Exception as e:
            # Emergency fallback - show error in log
            self._log_message(f"CRITICAL DISPLAY ERROR: {str(e)}")
            try:
                # Try to show at least that we received something
                error_text = f"[{timestamp}] {direction}: [DISPLAY ERROR - DATA RECEIVED]\n"
                self.main_display.append(error_text)
            except Exception:
                pass  # If even this fails, we can't display anything
    
    def _manage_display_buffer(self):
        """Manage display buffer size."""
        max_lines = self.buffer_size_spin.value()
        
        # Main display
        document = self.main_display.document()
        if document.blockCount() > max_lines:
            cursor = QTextCursor(document)
            cursor.movePosition(QTextCursor.Start)
            cursor.movePosition(QTextCursor.Down, QTextCursor.KeepAnchor, 
                               document.blockCount() - max_lines)
            cursor.removeSelectedText()
        
        # Raw display
        lines = self.raw_display.toPlainText().split('\n')
        if len(lines) > max_lines:
            self.raw_display.setPlainText('\n'.join(lines[-max_lines:]))
    
    def _send_data(self):
        """Send data through serial port."""
        try:
            if not self.serial_handler.is_connected():
                QMessageBox.warning(self, "Warning", "Not connected to any port")
                return
            
            text = self.send_text.text()
            if not text:
                return
            
            # Add line ending - updated to handle new labels
            line_ending_label = self.line_ending_combo.currentText()
            if line_ending_label == "None":
                line_ending = ""
            elif line_ending_label == "LF (\\n)":
                line_ending = "\n"
            elif line_ending_label == "CR (\\r)":
                line_ending = "\r"
            elif line_ending_label == "CRLF (\\r\\n)":
                line_ending = "\r\n"
            else:
                line_ending = line_ending_label  # Fallback to raw text
            
            if line_ending:
                text += line_ending
            
            # Convert based on format
            format_type = self.send_format_combo.currentText()
            try:
                if format_type == "Hex":
                    # Convert hex string to bytes
                    text = text.replace(' ', '')
                    data = bytes.fromhex(text)
                elif format_type == "Binary":
                    # Convert binary string to bytes
                    data = int(text, 2).to_bytes((len(text) + 7) // 8, byteorder='big')
                else:
                    # Text format
                    data = text.encode('utf-8')
            except ValueError as e:
                QMessageBox.critical(self, "Error", f"Invalid {format_type} format: {e}")
                return
            
            # Send data
            success = self.serial_handler.send_data(data)
            
            if success:
                # Update statistics
                self.connection_stats['bytes_sent'] += len(data)
                self.connection_stats['messages_sent'] += 1
                self.connection_stats['last_activity'] = time.time()
                
                # Store in log
                timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
                log_entry = {
                    'timestamp': timestamp,
                    'direction': 'TX',
                    'data': text,
                    'raw_data': data
                }
                self.sent_data_log.append(log_entry)
                
                # Display sent data
                self._display_data(timestamp, 'TX', text, data)
                
                # Clear send text
                self.send_text.clear()
            else:
                QMessageBox.critical(self, "Error", "Failed to send data")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Send error: {e}")
    
    def _send_quick_command(self, command):
        """Send a quick command."""
        self.send_text.setText(command)
        self._send_data()
    
    def _monitor_connection(self):
        """Monitor connection status for auto-reconnect."""
        if self.auto_reconnect and not self.serial_handler.is_connected():
            self._log_message("Connection lost, attempting to reconnect...")
            self._connect()
    
    def _toggle_auto_reconnect(self, enabled):
        """Toggle auto-reconnect feature."""
        self.auto_reconnect = enabled
        if enabled and self.serial_handler.is_connected():
            self.connection_monitor_timer.start(1000)
        else:
            self.connection_monitor_timer.stop()
    
    def _reconnect(self):
        """Reconnect to the current port."""
        if self.serial_handler.is_connected():
            self._disconnect()
        self._connect()
    
    def _update_statistics_display(self):
        """Update statistics display."""
        try:
            # Update connection time
            if self.serial_handler.is_connected() and 'connection_time' in self.connection_stats:
                elapsed = time.time() - self.connection_stats['connection_time']
                hours = int(elapsed // 3600)
                minutes = int((elapsed % 3600) // 60)
                seconds = int(elapsed % 60)
                self.connection_time_label.setText(f"Connection: {hours:02d}:{minutes:02d}:{seconds:02d}")
            else:
                self.connection_time_label.setText("Connection: --:--:--")
            
            # Update byte counters
            self.bytes_rx_label.setText(f"RX: {self.connection_stats['bytes_received']} bytes")
            self.bytes_tx_label.setText(f"TX: {self.connection_stats['bytes_sent']} bytes")
            self.messages_rx_label.setText(f"RX msgs: {self.connection_stats['messages_received']}")
            self.messages_tx_label.setText(f"TX msgs: {self.connection_stats['messages_sent']}")
            
            # Calculate data rate
            if 'last_activity' in self.connection_stats and self.connection_stats['last_activity']:
                elapsed = time.time() - self.connection_stats['last_activity']
                if elapsed < 5:  # Recent activity
                    rate = self.connection_stats['bytes_received'] / max(1, elapsed)
                    self.data_rate_label.setText(f"Rate: {rate:.1f} B/s")
                    self.rate_indicator.setText(f"{rate:.1f} B/s")
                else:
                    self.data_rate_label.setText("Rate: 0 B/s")
                    self.rate_indicator.setText("0 B/s")
            
            # Update statistics table
            self._update_statistics_table()
            
        except Exception as e:
            self._log_message(f"Statistics update error: {e}")
    
    def _update_statistics_table(self):
        """Update the statistics table."""
        try:
            stats_data = [
                ("Connection Status", "Connected" if self.serial_handler.is_connected() else "Disconnected"),
                ("Port", self.port_combo.currentText().split(" - ")[0] if self.serial_handler.is_connected() else "None"),
                ("Baud Rate", self.baud_combo.currentText() if self.serial_handler.is_connected() else "None"),
                ("Bytes Received", str(self.connection_stats['bytes_received'])),
                ("Bytes Sent", str(self.connection_stats['bytes_sent'])),
                ("Messages Received", str(self.connection_stats['messages_received'])),
                ("Messages Sent", str(self.connection_stats['messages_sent'])),
                ("Total Messages", str(self.connection_stats['messages_received'] + self.connection_stats['messages_sent'])),
                ("Total Bytes", str(self.connection_stats['bytes_received'] + self.connection_stats['bytes_sent']))
            ]
            
            self.stats_table.setRowCount(len(stats_data))
            
            for row, (prop, value) in enumerate(stats_data):
                self.stats_table.setItem(row, 0, QTableWidgetItem(prop))
                self.stats_table.setItem(row, 1, QTableWidgetItem(value))
            
        except Exception as e:
            self._log_message(f"Statistics table update error: {e}")
    
    def _reset_statistics(self):
        """Reset all statistics."""
        self.connection_stats = {
            'bytes_received': 0,
            'bytes_sent': 0,
            'messages_received': 0,
            'messages_sent': 0,
            'connection_time': time.time() if self.serial_handler.is_connected() else 0,
            'last_activity': None
        }
        self._update_statistics_display()
        self._log_message("Statistics reset")
    
    def _clear_display(self):
        """Clear all display areas."""
        self.main_display.clear()
        self.raw_display.clear()
        self.log_display.clear()
        self._log_message("Display cleared")
    
    def _log_message(self, message):
        """Add message to log."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_text = f"[{timestamp}] {message}\n"
        self.log_display.append(log_text)
        
        # Also update status bar
        self.status_message.setText(message)
    
    def _new_session(self):
        """Start a new session."""
        self._clear_display()
        self._reset_statistics()
        self.received_data_log.clear()
        self.sent_data_log.clear()
        self._log_message("New session started")
    
    def _save_log(self):
        """Save current log to file."""
        try:
            filename, _ = QFileDialog.getSaveFileName(
                self, "Save Log", f"serial_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                "Text files (*.txt);;All files (*.*)"
            )
            
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(f"Serial Monitor Log - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write("=" * 50 + "\n\n")
                    f.write(self.log_display.toPlainText())
                
                self._log_message(f"Log saved to {filename}")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save log: {e}")
    
    def _export_data(self):
        """Export data in various formats."""
        try:
            filename, selected_filter = QFileDialog.getSaveFileName(
                self, "Export Data", f"serial_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                "CSV files (*.csv);;JSON files (*.json);;Text files (*.txt);;All files (*.*)"
            )
            
            if filename:
                if 'csv' in selected_filter.lower():
                    self._export_to_csv(filename)
                elif 'json' in selected_filter.lower():
                    self._export_to_json(filename)
                else:
                    self._export_to_text(filename)
                
                self._log_message(f"Data exported to {filename}")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to export data: {e}")
    
    def _export_to_csv(self, filename):
        """Export data to CSV format."""
        import csv
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Timestamp', 'Direction', 'Data', 'Raw Data (Hex)'])
            
            # Combine and sort all data
            all_data = self.received_data_log + self.sent_data_log
            all_data.sort(key=lambda x: x['timestamp'])
            
            for entry in all_data:
                raw_hex = entry['raw_data'].hex() if isinstance(entry['raw_data'], bytes) else str(entry['raw_data'])
                writer.writerow([entry['timestamp'], entry['direction'], entry['data'], raw_hex])
    
    def _export_to_json(self, filename):
        """Export data to JSON format."""
        export_data = {
            'export_time': datetime.now().isoformat(),
            'statistics': self.connection_stats,
            'received_data': self.received_data_log,
            'sent_data': self.sent_data_log
        }
        
        # Convert bytes to hex strings for JSON serialization
        def convert_bytes(obj):
            if isinstance(obj, bytes):
                return obj.hex()
            elif isinstance(obj, dict):
                return {k: convert_bytes(v) for k, v in obj.items()}
            elif isinstance(obj, list):
                return [convert_bytes(item) for item in obj]
            return obj
        
        export_data = convert_bytes(export_data)
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
    
    def _export_to_text(self, filename):
        """Export data to text format."""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Serial Monitor Data Export\n")
            f.write(f"Export Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 50 + "\n\n")
            
            # Statistics
            f.write("STATISTICS:\n")
            f.write(f"Bytes Received: {self.connection_stats['bytes_received']}\n")
            f.write(f"Bytes Sent: {self.connection_stats['bytes_sent']}\n")
            f.write(f"Messages Received: {self.connection_stats['messages_received']}\n")
            f.write(f"Messages Sent: {self.connection_stats['messages_sent']}\n")
            f.write("\n")
            
            # Data log
            f.write("DATA LOG:\n")
            all_data = self.received_data_log + self.sent_data_log
            all_data.sort(key=lambda x: x['timestamp'])
            
            for entry in all_data:
                f.write(f"[{entry['timestamp']}] {entry['direction']}: {entry['data']}\n")
    
    def _show_settings_dialog(self):
        """Show settings configuration dialog."""
        dialog = QDialog(self)
        dialog.setWindowTitle("Settings")
        dialog.setModal(True)
        dialog.resize(400, 300)
        
        layout = QVBoxLayout(dialog)
        
        # Create settings form
        form_layout = QFormLayout()
        
        # Auto-save settings
        auto_save_checkbox = QCheckBox()
        auto_save_checkbox.setChecked(self.settings['auto_save'])
        form_layout.addRow("Auto-save log:", auto_save_checkbox)
        
        auto_save_interval_spin = QSpinBox()
        auto_save_interval_spin.setRange(60, 3600)
        auto_save_interval_spin.setValue(self.settings['auto_save_interval'])
        auto_save_interval_spin.setSuffix(" seconds")
        form_layout.addRow("Auto-save interval:", auto_save_interval_spin)
        
        # Display settings
        max_lines_spin = QSpinBox()
        max_lines_spin.setRange(100, 10000)
        max_lines_spin.setValue(self.settings['max_display_lines'])
        form_layout.addRow("Max display lines:", max_lines_spin)
        
        highlight_sent_checkbox = QCheckBox()
        highlight_sent_checkbox.setChecked(self.settings['highlight_sent'])
        form_layout.addRow("Highlight sent data:", highlight_sent_checkbox)
        
        highlight_received_checkbox = QCheckBox()
        highlight_received_checkbox.setChecked(self.settings['highlight_received'])
        form_layout.addRow("Highlight received data:", highlight_received_checkbox)
        
        layout.addLayout(form_layout)
        
        # Dialog buttons
        button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        button_box.accepted.connect(dialog.accept)
        button_box.rejected.connect(dialog.reject)
        layout.addWidget(button_box)
        
        if dialog.exec_() == QDialog.Accepted:
            # Apply settings
            self.settings['auto_save'] = auto_save_checkbox.isChecked()
            self.settings['auto_save_interval'] = auto_save_interval_spin.value()
            self.settings['max_display_lines'] = max_lines_spin.value()
            self.settings['highlight_sent'] = highlight_sent_checkbox.isChecked()
            self.settings['highlight_received'] = highlight_received_checkbox.isChecked()
            
            self._log_message("Settings updated")
    
    def _change_theme(self, theme_name):
        """Change the application theme."""
        # Update theme actions - uncheck all, check selected
        for name, action in self.theme_actions.items():
            action.setChecked(name == theme_name)
        
        # Apply the theme
        from .ui.vscode_theme import apply_theme
        app = QApplication.instance()
        apply_theme(app, theme_name)
        
        # Update button styles to match theme
        self._update_button_styles_for_theme(theme_name)
        
        self._log_message(f"Theme changed to {theme_name}")
    
    def _update_button_styles_for_theme(self, theme_name):
        """Update button styles to match the current theme."""
        from .ui.vscode_theme import THEMES
        
        # Get the theme class
        theme_class = THEMES.get(theme_name, THEMES["Light Green"])
        
        # Apply button stylesheet to all buttons
        button_style = theme_class.get_button_stylesheet()
        
        # Update specific buttons
        buttons_to_update = [
            self.connect_btn,
            self.refresh_btn,
            self.send_btn,
            # Quick send buttons
        ]
        
        # Add quick send buttons
        for i in range(self._get_quick_buttons_parent_layout().count()):
            item = self._get_quick_buttons_parent_layout().itemAt(i)
            if item and item.widget():
                widget = item.widget()
                if isinstance(widget, QPushButton):
                    buttons_to_update.append(widget)
        
        # Add action buttons
        action_buttons = [
            # We'll need to store references to these buttons
        ]
        
        # Apply styles
        for button in buttons_to_update:
            if button:
                button.setStyleSheet(button_style)
        
        # Update other UI elements
        input_style = theme_class.get_input_stylesheet()
        checkbox_style = theme_class.get_checkbox_stylesheet()
        
        # Apply to input elements
        self.send_text.setStyleSheet(input_style)
        self.port_combo.setStyleSheet(input_style)
        self.baud_combo.setStyleSheet(input_style)
        self.databits_combo.setStyleSheet(input_style)
        self.parity_combo.setStyleSheet(input_style)
        self.stopbits_combo.setStyleSheet(input_style)
        self.display_mode_combo.setStyleSheet(input_style)
        self.send_format_combo.setStyleSheet(input_style)
        self.line_ending_combo.setStyleSheet(input_style)
        self.buffer_size_spin.setStyleSheet(input_style)
        
        # Apply to checkboxes
        self.timestamp_checkbox.setStyleSheet(checkbox_style)
        self.line_numbers_checkbox.setStyleSheet(checkbox_style)
        self.auto_scroll_checkbox.setStyleSheet(checkbox_style)
        self.direction_indicators_checkbox.setStyleSheet(checkbox_style)
        self.rts_checkbox.setStyleSheet(checkbox_style)
        self.dtr_checkbox.setStyleSheet(checkbox_style)
        self.auto_reconnect_checkbox.setStyleSheet(checkbox_style)
    
    def _get_quick_buttons_parent_layout(self):
        """Get the parent layout containing quick send buttons."""
        # This is a helper method to find the quick buttons layout
        # We'll need to modify how we store button references
        return self  # Placeholder, will implement properly
    
    def closeEvent(self, event):
        """Handle application close event."""
        try:
            if self.serial_handler.is_connected():
                self.serial_handler.disconnect()
        except Exception:
            pass
        
        event.accept()


def main():
    """Main entry point for the GUI application."""
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName(APP_NAME)
    app.setApplicationVersion("2.0")
    
    # Check for existing instance using Qt's single instance mechanism
    # Try to connect to an existing instance
    from PyQt5.QtNetwork import QLocalSocket, QLocalServer
    import tempfile
    import os
    
    # Create a unique server name based on the application name
    server_name = f"{APP_NAME}_instance"
    
    # Try to connect to an existing instance
    socket = QLocalSocket()
    socket.connectToServer(server_name)
    
    if socket.waitForConnected(1000):
        # Another instance is already running
        print("Serial Monitor is already running. Bringing it to foreground...")
        # Send a message to the existing instance to bring it to foreground
        socket.write(b"RAISE_WINDOW")
        socket.flush()
        socket.close()
        return 0
    
    socket.close()
    
    # Apply default theme
    try:
        from .ui.vscode_theme import apply_theme
        apply_theme(app, "Light Green")
    except Exception as e:
        print(f"Warning: Could not apply theme: {e}")
    
    # Create local server to prevent other instances and handle messages
    server = QLocalServer()
    
    def handle_new_connection():
        """Handle new connection from another instance attempt."""
        socket = server.nextPendingConnection()
        if socket:
            def read_data():
                if socket.bytesAvailable() > 0:
                    data = socket.readAll().data()
                    if data == b"RAISE_WINDOW":
                        # Bring the main window to foreground
                        for widget in app.topLevelWidgets():
                            if isinstance(widget, SerialMonitorGUI) and widget.isVisible():
                                widget.raise_()
                                widget.activateWindow()
                                break
                socket.close()
            
            socket.readyRead.connect(read_data)
    
    server.newConnection.connect(handle_new_connection)
    server.listen(server_name)
    
    # Store server reference to keep it alive
    app.setProperty("single_instance_server", server)
    
    # Create and show main window
    window = SerialMonitorGUI()
    window.show()
    
    # Store window reference
    app.setProperty("main_window", window)
    
    # Run application
    return app.exec_()


if __name__ == "__main__":
    sys.exit(main())