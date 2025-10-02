    @staticmethod
    def get_stylesheet() -> str:
        """Get complete Light Green professional stylesheet."""
        return f"""
        /* Main Window */
        QMainWindow {{
            background-color: {{{VSCodeTheme.BACKGROUND}}};
            color: {{{VSCodeTheme.TEXT_PRIMARY}}};
            font-family: 'Segoe UI', 'Arial', sans-serif;
            font-size: 7pt;
        }}
        
        /* Menu Bar */
        QMenuBar {{
            background-color: {{{VSCodeTheme.SIDEBAR}}};
            color: {{{VSCodeTheme.TEXT_PRIMARY}}};
            border: none;
            padding: 2px;
        }}
        
        QMenuBar::item {{
            background-color: transparent;
            padding: 4px 8px;
            margin: 0px;
        }}
        
        QMenuBar::item:selected {{
            background-color: {{{VSCodeTheme.BUTTON_HOVER}}};
            color: white;
        }}
        
        QMenu {{
            background-color: {{{VSCodeTheme.INPUT_BACKGROUND}}};
            color: {{{VSCodeTheme.TEXT_PRIMARY}}};
            border: 1px solid {{{VSCodeTheme.BORDER}}};
        }}
        
        QMenu::item {{
            padding: 4px 20px;
        }}
        
        QMenu::item:selected {{
            background-color: {{{VSCodeTheme.BUTTON_HOVER}}};
            color: white;
        }}
        
        /* Toolbar */
        QToolBar {{
            background-color: {{{VSCodeTheme.SIDEBAR}}};
            border: none;
            spacing: 3px;
            padding: 4px;
        }}
        
        /* Buttons */
        QPushButton {{
            background-color: {{{VSCodeTheme.BUTTON_BACKGROUND}}};
            color: white;
            border: 1px solid {{{VSCodeTheme.BORDER}}};
            border-radius: 4px;
            padding: 8px 16px;
            font-weight: bold;
            min-height: 20px;
        }}
        
        QPushButton:hover {{
            background-color: {{{VSCodeTheme.BUTTON_HOVER}}};
        }}
        
        QPushButton:pressed {{
            background-color: {{{VSCodeTheme.BUTTON_PRESSED}}};
        }}
        
        QPushButton:disabled {{
            background-color: {{{VSCodeTheme.BORDER}}};
            color: {{{VSCodeTheme.TEXT_SECONDARY}}};
        }}
        
        /* Secondary Buttons */
        QPushButton[class="secondary"] {{
            background-color: {{{VSCodeTheme.INPUT_BACKGROUND}}};
            color: {{{VSCodeTheme.TEXT_PRIMARY}}};
            border: 1px solid {{{VSCodeTheme.BORDER}}};
        }}
        
        QPushButton[class="secondary"]:hover {{
            background-color: {{{VSCodeTheme.BORDER_LIGHT}}};
        }}
        
        /* Success Buttons */
        QPushButton[class="success"] {{
            background-color: {{{VSCodeTheme.STATUS_CONNECTED}}};
            color: white;
        }}
        
        /* Error Buttons */
        QPushButton[class="error"] {{
            background-color: {{{VSCodeTheme.STATUS_DISCONNECTED}}};
            color: white;
        }}
        
        /* Input Fields */
        QLineEdit {{
            background-color: {{{VSCodeTheme.INPUT_BACKGROUND}}};
            color: {{{VSCodeTheme.TEXT_PRIMARY}}};
            border: 2px solid {{{VSCodeTheme.INPUT_BORDER}}};
            border-radius: 4px;
            padding: 8px;
            font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
        }}
        
        QLineEdit:focus {{
            border: 2px solid {{{VSCodeTheme.INPUT_FOCUS}}};
        }}
        
        /* ComboBox */
        QComboBox {{
            background-color: {{{VSCodeTheme.INPUT_BACKGROUND}}};
            color: {{{VSCodeTheme.TEXT_PRIMARY}}};
            border: 2px solid {{{VSCodeTheme.INPUT_BORDER}}};
            border-radius: 4px;
            padding: 6px 10px;
            min-width: 100px;
        }}
        
        QComboBox:hover {{
            border: 2px solid {{{VSCodeTheme.INPUT_FOCUS}}};
        }}
        
        QComboBox::drop-down {{
            border: none;
            width: 20px;
        }}
        
        QComboBox::down-arrow {{
            image: none;
            border-left: 4px solid transparent;
            border-right: 4px solid transparent;
            border-top: 4px solid {{{VSCodeTheme.TEXT_SECONDARY}}};
            margin-right: 6px;
        }}
        
        QComboBox QAbstractItemView {{
            background-color: {{{VSCodeTheme.INPUT_BACKGROUND}}};
            color: {{{VSCodeTheme.TEXT_PRIMARY}}};
            border: 1px solid {{{VSCodeTheme.BORDER}}};
            selection-background-color: {{{VSCodeTheme.BUTTON_HOVER}}};
            selection-color: white;
        }}
        
        /* Text Areas */
        QTextEdit {{
            background-color: {{{VSCodeTheme.EDITOR_BACKGROUND}}};
            color: {{{VSCodeTheme.TEXT_PRIMARY}}};
            border: 2px solid {{{VSCodeTheme.BORDER}}};
            border-radius: 4px;
            font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
            font-size: 7pt;
            line-height: 1.4;
            padding: 8px;
        }}
        
        /* Labels */
        QLabel {{
            color: {{{VSCodeTheme.TEXT_PRIMARY}}};
            font-weight: normal;
        }}
        
        QLabel[class="title"] {{
            color: {{{VSCodeTheme.TEXT_ACCENT}}};
            font-weight: bold;
            font-size: 9pt;
        }}
        
        QLabel[class="subtitle"] {{
            color: {{{VSCodeTheme.TEXT_SECONDARY}}};
            font-size: 7pt;
        }}
        
        /* CheckBox */
        QCheckBox {{
            color: {{{VSCodeTheme.TEXT_PRIMARY}}};
            spacing: 10px;
            font-size: 7pt;
        }}
        
        QCheckBox::indicator {{
            width: 20px;
            height: 20px;
            border: 2px solid {{{VSCodeTheme.INPUT_BORDER}}};
            border-radius: 4px;
            background-color: {{{VSCodeTheme.INPUT_BACKGROUND}}};
        }}
        
        QCheckBox::indicator:hover {{
            border: 2px solid {{{VSCodeTheme.INPUT_FOCUS}}};
            background-color: {{{VSCodeTheme.INPUT_BACKGROUND}}};
        }}
        
        QCheckBox::indicator:checked {{
            background-color: {{{VSCodeTheme.INPUT_BACKGROUND}}};
            border: 2px solid {{{VSCodeTheme.STATUS_CONNECTED}}};
            image: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgdmlld0JveD0iMCAwIDE2IDE2Ij48cGF0aCBmaWxsPSIjMmQ0YTJkIiBkPSJNMTIgNGwtOCA4LTQtNCAxLjQxLTEuNDFMNS41OSA5LjE3bDYuNTktNi41OSAxLjQxIDEuNDF6Ii8+PC9zdmc+);
        }}
        
        QCheckBox::indicator:checked:hover {{
            background-color: {{{VSCodeTheme.INPUT_BACKGROUND}}};
            border: 2px solid {{{VSCodeTheme.STATUS_CONNECTED}}};
            image: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgdmlld0JveD0iMCAwIDE2IDE2Ij48cGF0aCBmaWxsPSIjMmQ0YTJkIiBkPSJNMTIgNGwtOCA4LTQtNCAxLjQxLTEuNDFMNS41OSA5LjE3bDYuNTktNi41OSAxLjQxIDEuNDF6Ii8+PC9zdmc+);
        }}
        
        /* Status Bar */
        QStatusBar {{
            background-color: {{{VSCodeTheme.PANEL_BACKGROUND}}};
            color: {{{VSCodeTheme.TEXT_SECONDARY}}};
            border-top: 1px solid {{{VSCodeTheme.BORDER}}};
            font-size: 7pt;
        }}
        
        /* Splitter */
        QSplitter::handle {{
            background-color: {{{VSCodeTheme.BORDER}}};
        }}
        
        QSplitter::handle:horizontal {{
            width: 2px;
        }}
        
        QSplitter::handle:vertical {{
            height: 2px;
        }}
        
        /* Group Box */
        QGroupBox {{
            color: {{{VSCodeTheme.TEXT_ACCENT}}};
            font-weight: bold;
            border: 2px solid {{{VSCodeTheme.BORDER}}};
            border-radius: 6px;
            margin-top: 12px;
            padding-top: 12px;
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 8px;
            background-color: {{{VSCodeTheme.BACKGROUND}}};
        }}
        
        /* Frame */
        QFrame {{
            background-color: {{{VSCodeTheme.BACKGROUND}}};
            border: 1px solid {{{VSCodeTheme.BORDER}}};
            border-radius: 4px;
        }}
        
        /* Scrollbar */
        QScrollBar:vertical {{
            background-color: {{{VSCodeTheme.SIDEBAR}}};
            width: 12px;
            margin: 0;
        }}
        
        QScrollBar::handle:vertical {{
            background-color: {{{VSCodeTheme.BORDER}}};
            border-radius: 6px;
            min-height: 20px;
        }}
        
        QScrollBar::handle:vertical:hover {{
            background-color: {{{VSCodeTheme.BORDER_LIGHT}}};
        }}
        
        QScrollBar::add-line:vertical,
        QScrollBar::sub-line:vertical {{
            border: none;
            background: none;
        }}
        """