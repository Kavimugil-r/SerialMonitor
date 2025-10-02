"""
Theme system for Serial Monitor.
Provides multiple professional themes with modern appearance.
"""

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPalette, QColor
from PyQt5.QtWidgets import QApplication


class BaseTheme:
    """Base theme class with common functionality."""
    
    # Default colors (to be overridden by subclasses)
    BACKGROUND = "#ffffff"
    SIDEBAR = "#f0f0f0"
    EDITOR_BACKGROUND = "#ffffff"
    PANEL_BACKGROUND = "#f0f0f0"
    
    # Text Colors
    TEXT_PRIMARY = "#000000"
    TEXT_SECONDARY = "#666666"
    TEXT_ACCENT = "#333333"
    TEXT_SUCCESS = "#00aa00"
    TEXT_ERROR = "#cc0000"
    TEXT_WARNING = "#ff8c00"
    
    # Border Colors
    BORDER = "#cccccc"
    BORDER_LIGHT = "#eeeeee"
    
    # Button Colors
    BUTTON_BACKGROUND = "#0078d4"
    BUTTON_HOVER = "#106ebe"
    BUTTON_PRESSED = "#005a9e"
    
    # Input Colors
    INPUT_BACKGROUND = "#ffffff"
    INPUT_BORDER = "#cccccc"
    INPUT_FOCUS = "#0078d4"
    
    # Status Colors
    STATUS_CONNECTED = "#00aa00"
    STATUS_DISCONNECTED = "#cc0000"
    STATUS_WARNING = "#ff8c00"
    
    @classmethod
    def get_stylesheet(cls) -> str:
        """Get complete stylesheet for the theme."""
        return f"""
        /* Main Window */
        QMainWindow {{
            background-color: {cls.BACKGROUND};
            color: {cls.TEXT_PRIMARY};
            font-family: 'Segoe UI', 'Arial', sans-serif;
            font-size: 9pt;
        }}
        
        /* Menu Bar */
        QMenuBar {{
            background-color: {cls.SIDEBAR};
            color: {cls.TEXT_PRIMARY};
            border: none;
            padding: 2px;
        }}
        
        QMenuBar::item {{
            background-color: transparent;
            padding: 4px 8px;
            margin: 0px;
        }}
        
        QMenuBar::item:selected {{
            background-color: {cls.BUTTON_HOVER};
            color: white;
        }}
        
        QMenu {{
            background-color: {cls.INPUT_BACKGROUND};
            color: {cls.TEXT_PRIMARY};
            border: 1px solid {cls.BORDER};
        }}
        
        QMenu::item {{
            padding: 4px 20px;
        }}
        
        QMenu::item:selected {{
            background-color: {cls.BUTTON_HOVER};
            color: white;
        }}
        
        /* Toolbar */
        QToolBar {{
            background-color: {cls.SIDEBAR};
            border: none;
            spacing: 3px;
            padding: 4px;
        }}
        
        /* Buttons */
        QPushButton {{
            background-color: {cls.BUTTON_BACKGROUND};
            color: white;
            border: 1px solid {cls.BORDER};
            border-radius: 4px;
            padding: 8px 16px;
            font-weight: bold;
            min-height: 20px;
            font-size: 9pt;
        }}
        
        QPushButton:hover {{
            background-color: {cls.BUTTON_HOVER};
        }}
        
        QPushButton:pressed {{
            background-color: {cls.BUTTON_PRESSED};
        }}
        
        QPushButton:disabled {{
            background-color: {cls.BORDER};
            color: {cls.TEXT_SECONDARY};
        }}
        
        /* Secondary Buttons */
        QPushButton[class="secondary"] {{
            background-color: {cls.INPUT_BACKGROUND};
            color: {cls.TEXT_PRIMARY};
            border: 1px solid {cls.BORDER};
        }}
        
        QPushButton[class="secondary"]:hover {{
            background-color: {cls.BORDER_LIGHT};
        }}
        
        /* Success Buttons */
        QPushButton[class="success"] {{
            background-color: {cls.STATUS_CONNECTED};
            color: white;
        }}
        
        /* Error Buttons */
        QPushButton[class="error"] {{
            background-color: {cls.STATUS_DISCONNECTED};
            color: white;
        }}
        
        /* Input Fields */
        QLineEdit {{
            background-color: {cls.INPUT_BACKGROUND};
            color: {cls.TEXT_PRIMARY};
            border: 2px solid {cls.INPUT_BORDER};
            border-radius: 4px;
            padding: 8px;
            font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
            font-size: 9pt;
        }}
        
        QLineEdit:focus {{
            border: 2px solid {cls.INPUT_FOCUS};
        }}
        
        /* ComboBox */
        QComboBox {{
            background-color: {cls.INPUT_BACKGROUND};
            color: {cls.TEXT_PRIMARY};
            border: 2px solid {cls.INPUT_BORDER};
            border-radius: 4px;
            padding: 6px 10px;
            min-width: 100px;
            font-size: 9pt;
            min-height: 20px;
        }}
        
        QComboBox:hover {{
            border: 2px solid {cls.INPUT_FOCUS};
        }}
        
        QComboBox::drop-down {{
            border: none;
            width: 20px;
        }}
        
        QComboBox::down-arrow {{
            image: none;
            border-left: 4px solid transparent;
            border-right: 4px solid transparent;
            border-top: 4px solid {cls.TEXT_SECONDARY};
            margin-right: 6px;
        }}
        
        QComboBox QAbstractItemView {{
            background-color: {cls.INPUT_BACKGROUND};
            color: {cls.TEXT_PRIMARY};
            border: 1px solid {cls.BORDER};
            selection-background-color: {cls.BUTTON_HOVER};
            selection-color: white;
            font-size: 9pt;
        }}
        
        /* Text Areas */
        QTextEdit {{
            background-color: {cls.EDITOR_BACKGROUND};
            color: {cls.TEXT_PRIMARY};
            border: 2px solid {cls.BORDER};
            border-radius: 4px;
            font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
            font-size: 9pt;
            line-height: 1.4;
            padding: 8px;
        }}
        
        /* Labels */
        QLabel {{
            color: {cls.TEXT_PRIMARY};
            font-weight: normal;
        }}
        
        QLabel[class="title"] {{
            color: {cls.TEXT_ACCENT};
            font-weight: bold;
            font-size: 11pt;
        }}
        
        QLabel[class="subtitle"] {{
            color: {cls.TEXT_SECONDARY};
            font-size: 9pt;
        }}
        
        /* CheckBox */
        QCheckBox {{
            color: {cls.TEXT_PRIMARY};
            spacing: 10px;
            font-size: 9pt;
        }}
        
        QCheckBox::indicator {{
            width: 20px;
            height: 20px;
            border: 2px solid {cls.INPUT_BORDER};
            border-radius: 4px;
            background-color: {cls.INPUT_BACKGROUND};
        }}
        
        QCheckBox::indicator:hover {{
            border: 2px solid {cls.INPUT_FOCUS};
            background-color: {cls.INPUT_BACKGROUND};
        }}
        
        QCheckBox::indicator:checked {{
            background-color: {cls.INPUT_BACKGROUND};
            border: 2px solid {cls.STATUS_CONNECTED};
            image: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgdmlld0JveD0iMCAwIDE2IDE2Ij48cGF0aCBmaWxsPSIjMmQ0YTJkIiBkPSJNMTIgNGwtOCA4LTQtNCAxLjQxLTEuNDFMNS41OSA5LjE3bDYuNTktNi41OSAxLjQxIDEuNDF6Ii8+PC9zdmc+);
        }}
        
        QCheckBox::indicator:checked:hover {{
            background-color: {cls.INPUT_BACKGROUND};
            border: 2px solid {cls.STATUS_CONNECTED};
            image: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgaGVpZ2h0PSIxNiIgdmlld0JveD0iMCAwIDE2IDE2Ij48cGF0aCBmaWxsPSIjMmQ0YTJkIiBkPSJNMTIgNGwtOCA4LTQtNCAxLjQxLTEuNDFMNS41OSA5LjE3bDYuNTktNi41OSAxLjQxIDEuNDF6Ii8+PC9zdmc+);
        }}
        
        /* SpinBox */
        QSpinBox {{
            background-color: {cls.INPUT_BACKGROUND};
            color: {cls.TEXT_PRIMARY};
            border: 2px solid {cls.INPUT_BORDER};
            border-radius: 4px;
            padding: 6px 10px;
            font-size: 9pt;
            min-height: 20px;
        }}
        
        QSpinBox:hover {{
            border: 2px solid {cls.INPUT_FOCUS};
        }}
        
        QSpinBox::up-button, QSpinBox::down-button {{
            background-color: {cls.SIDEBAR};
            border: 1px solid {cls.BORDER};
            width: 16px;
        }}
        
        QSpinBox::up-button:hover, QSpinBox::down-button:hover {{
            background-color: {cls.BORDER_LIGHT};
        }}
        
        /* Status Bar */
        QStatusBar {{
            background-color: {cls.PANEL_BACKGROUND};
            color: {cls.TEXT_SECONDARY};
            border-top: 1px solid {cls.BORDER};
            font-size: 9pt;
        }}
        
        /* Splitter */
        QSplitter::handle {{
            background-color: {cls.BORDER};
        }}
        
        QSplitter::handle:horizontal {{
            width: 2px;
        }}
        
        QSplitter::handle:vertical {{
            height: 2px;
        }}
        
        /* Group Box */
        QGroupBox {{
            color: {cls.TEXT_ACCENT};
            font-weight: bold;
            border: 2px solid {cls.BORDER};
            border-radius: 6px;
            margin-top: 12px;
            padding-top: 12px;
            font-size: 11pt;
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 8px;
            background-color: {cls.BACKGROUND};
        }}
        
        /* Frame */
        QFrame {{
            background-color: {cls.BACKGROUND};
            border: 1px solid {cls.BORDER};
            border-radius: 4px;
        }}
        
        /* Scrollbar */
        QScrollBar:vertical {{
            background-color: {cls.SIDEBAR};
            width: 12px;
            margin: 0;
        }}
        
        QScrollBar::handle:vertical {{
            background-color: {cls.BORDER};
            border-radius: 6px;
            min-height: 20px;
        }}
        
        QScrollBar::handle:vertical:hover {{
            background-color: {cls.BORDER_LIGHT};
        }}
        
        QScrollBar::add-line:vertical,
        QScrollBar::sub-line:vertical {{
            border: none;
            background: none;
        }}
        
        /* Tab Widget */
        QTabWidget::pane {{
            border: 1px solid {cls.BORDER};
            border-radius: 4px;
        }}
        
        QTabBar::tab {{
            background-color: {cls.SIDEBAR};
            color: {cls.TEXT_PRIMARY};
            padding: 8px 16px;
            border: 1px solid {cls.BORDER};
            border-bottom: none;
            border-top-left-radius: 4px;
            border-top-right-radius: 4px;
        }}
        
        QTabBar::tab:selected {{
            background-color: {cls.BACKGROUND};
            border-bottom: 1px solid {cls.BACKGROUND};
        }}
        
        QTabBar::tab:hover {{
            background-color: {cls.BORDER_LIGHT};
        }}
        """
    
    @classmethod
    def apply_theme(cls, app: QApplication):
        """Apply theme to the application."""
        app.setStyleSheet(cls.get_stylesheet())
        
        # Set application palette for better consistency
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor(cls.BACKGROUND))
        palette.setColor(QPalette.WindowText, QColor(cls.TEXT_PRIMARY))
        palette.setColor(QPalette.Base, QColor(cls.EDITOR_BACKGROUND))
        palette.setColor(QPalette.AlternateBase, QColor(cls.SIDEBAR))
        palette.setColor(QPalette.Text, QColor(cls.TEXT_PRIMARY))
        palette.setColor(QPalette.Button, QColor(cls.INPUT_BACKGROUND))
        palette.setColor(QPalette.ButtonText, QColor(cls.TEXT_PRIMARY))
        palette.setColor(QPalette.Highlight, QColor(cls.BUTTON_BACKGROUND))
        palette.setColor(QPalette.HighlightedText, QColor("white"))
        
        app.setPalette(palette)
    
    @staticmethod
    def get_font() -> QFont:
        """Get professional readable font."""
        font = QFont("Consolas", 9)
        if not font.exactMatch():
            font = QFont("Monaco", 9)
        if not font.exactMatch():
            font = QFont("Courier New", 9)
        if not font.exactMatch():
            font = QFont("Segoe UI", 9)
        font.setFixedPitch(True)
        return font


class LightGreenTheme(BaseTheme):
    """Light Green professional color scheme and styling."""
    
    # Light Green Theme Colors
    BACKGROUND = "#f0fff0"  # Light mint green
    SIDEBAR = "#e8f5e8"     # Slightly darker mint
    EDITOR_BACKGROUND = "#f8fff8"  # Very light green
    PANEL_BACKGROUND = "#e0f0e0"   # Light green
    
    # Text Colors
    TEXT_PRIMARY = "#2d4a2d"      # Dark green
    TEXT_SECONDARY = "#5a7a5a"    # Medium green
    TEXT_ACCENT = "#1a8b1a"       # Bright green
    TEXT_SUCCESS = "#228b22"      # Forest green
    TEXT_ERROR = "#dc143c"        # Crimson red
    TEXT_WARNING = "#ff8c00"      # Dark orange
    
    # Border Colors
    BORDER = "#b8d8b8"            # Light green border
    BORDER_LIGHT = "#c8e8c8"      # Very light green border
    
    # Button Colors
    BUTTON_BACKGROUND = "#4caf50"  # Material green
    BUTTON_HOVER = "#45a049"       # Darker green
    BUTTON_PRESSED = "#3d8b40"     # Even darker green
    
    # Input Colors
    INPUT_BACKGROUND = "#ffffff"   # White
    INPUT_BORDER = "#b8d8b8"       # Light green border
    INPUT_FOCUS = "#4caf50"        # Green focus
    
    # Status Colors
    STATUS_CONNECTED = "#228b22"   # Forest green
    STATUS_DISCONNECTED = "#dc143c" # Crimson red
    STATUS_WARNING = "#ff8c00"     # Dark orange


class PurpleTheme(BaseTheme):
    """Purple theme with light colors."""
    
    # Purple Theme Colors
    BACKGROUND = "#f5f0ff"  # Light purple
    SIDEBAR = "#e8e0f8"     # Slightly darker purple
    EDITOR_BACKGROUND = "#f8f0ff"  # Very light purple
    PANEL_BACKGROUND = "#e0d0f0"   # Light purple
    
    # Text Colors
    TEXT_PRIMARY = "#4a2d4a"      # Dark purple
    TEXT_SECONDARY = "#7a5a7a"    # Medium purple
    TEXT_ACCENT = "#8b1a8b"       # Bright purple
    TEXT_SUCCESS = "#8b228b"      # Purple success
    TEXT_ERROR = "#dc143c"        # Crimson red
    TEXT_WARNING = "#ff8c00"      # Dark orange
    
    # Border Colors
    BORDER = "#d8b8d8"            # Light purple border
    BORDER_LIGHT = "#e8c8e8"      # Very light purple border
    
    # Button Colors
    BUTTON_BACKGROUND = "#9c27b0"  # Material purple
    BUTTON_HOVER = "#7b1fa2"       # Darker purple
    BUTTON_PRESSED = "#6a1b9a"     # Even darker purple
    
    # Input Colors
    INPUT_BACKGROUND = "#ffffff"   # White
    INPUT_BORDER = "#d8b8d8"       # Light purple border
    INPUT_FOCUS = "#9c27b0"        # Purple focus
    
    # Status Colors
    STATUS_CONNECTED = "#8b228b"   # Purple success
    STATUS_DISCONNECTED = "#dc143c" # Crimson red
    STATUS_WARNING = "#ff8c00"     # Dark orange


class GreenYellowTheme(BaseTheme):
    """Green theme with yellow accents."""
    
    # Green Yellow Theme Colors
    BACKGROUND = "#f0fff0"  # Light green
    SIDEBAR = "#f8f8e0"     # Light yellow
    EDITOR_BACKGROUND = "#f8fff8"  # Very light green
    PANEL_BACKGROUND = "#e0f0e0"   # Light green
    
    # Text Colors
    TEXT_PRIMARY = "#2d4a2d"      # Dark green
    TEXT_SECONDARY = "#5a5a2d"    # Olive green
    TEXT_ACCENT = "#8b8b1a"       # Yellow-green
    TEXT_SUCCESS = "#228b22"      # Forest green
    TEXT_ERROR = "#dc143c"        # Crimson red
    TEXT_WARNING = "#ff8c00"      # Dark orange
    
    # Border Colors
    BORDER = "#b8d8b8"            # Light green border
    BORDER_LIGHT = "#e8e8c8"      # Light yellow border
    
    # Button Colors
    BUTTON_BACKGROUND = "#8bc34a"  # Light green
    BUTTON_HOVER = "#7cb342"       # Slightly darker green
    BUTTON_PRESSED = "#689f38"     # Even darker green
    
    # Input Colors
    INPUT_BACKGROUND = "#ffffff"   # White
    INPUT_BORDER = "#cddc39"       # Lime border
    INPUT_FOCUS = "#8bc34a"        # Light green focus
    
    # Status Colors
    STATUS_CONNECTED = "#228b22"   # Forest green
    STATUS_DISCONNECTED = "#dc143c" # Crimson red
    STATUS_WARNING = "#ff8c00"     # Dark orange


class DarkTheme(BaseTheme):
    """Dark theme for low-light environments."""
    
    # Dark Theme Colors
    BACKGROUND = "#1e1e1e"  # Dark background
    SIDEBAR = "#2d2d2d"     # Slightly lighter dark
    EDITOR_BACKGROUND = "#252526"  # Editor background
    PANEL_BACKGROUND = "#333333"   # Panel background
    
    # Text Colors
    TEXT_PRIMARY = "#ffffff"      # White text
    TEXT_SECONDARY = "#cccccc"    # Light gray text
    TEXT_ACCENT = "#4ec9b0"       # Teal accent
    TEXT_SUCCESS = "#4ec9b0"      # Teal success
    TEXT_ERROR = "#f48771"        # Light red error
    TEXT_WARNING = "#d7ba7d"      # Light yellow warning
    
    # Border Colors
    BORDER = "#3c3c3c"            # Dark border
    BORDER_LIGHT = "#444444"      # Lighter dark border
    
    # Button Colors
    BUTTON_BACKGROUND = "#094771"  # Dark blue
    BUTTON_HOVER = "#0c5d96"       # Slightly lighter blue
    BUTTON_PRESSED = "#063351"     # Darker blue
    
    # Input Colors
    INPUT_BACKGROUND = "#3c3c3c"   # Dark input background
    INPUT_BORDER = "#454545"       # Dark border
    INPUT_FOCUS = "#0078d4"        # Blue focus
    
    # Status Colors
    STATUS_CONNECTED = "#4ec9b0"   # Teal connected
    STATUS_DISCONNECTED = "#f48771" # Light red disconnected
    STATUS_WARNING = "#d7ba7d"     # Light yellow warning


class Themeless(BaseTheme):
    """No theme - default system appearance."""
    
    # Use default system colors
    BACKGROUND = "#ffffff"
    SIDEBAR = "#f0f0f0"
    EDITOR_BACKGROUND = "#ffffff"
    PANEL_BACKGROUND = "#f0f0f0"
    
    # Text Colors
    TEXT_PRIMARY = "#000000"
    TEXT_SECONDARY = "#666666"
    TEXT_ACCENT = "#333333"
    TEXT_SUCCESS = "#00aa00"
    TEXT_ERROR = "#cc0000"
    TEXT_WARNING = "#ff8c00"
    
    # Border Colors
    BORDER = "#cccccc"
    BORDER_LIGHT = "#eeeeee"
    
    # Button Colors
    BUTTON_BACKGROUND = "#0078d4"
    BUTTON_HOVER = "#106ebe"
    BUTTON_PRESSED = "#005a9e"
    
    # Input Colors
    INPUT_BACKGROUND = "#ffffff"
    INPUT_BORDER = "#cccccc"
    INPUT_FOCUS = "#0078d4"
    
    # Status Colors
    STATUS_CONNECTED = "#00aa00"
    STATUS_DISCONNECTED = "#cc0000"
    STATUS_WARNING = "#ff8c00"
    
    @classmethod
    def get_stylesheet(cls) -> str:
        """Get minimal stylesheet for themeless appearance."""
        return ""


# Theme registry
THEMES = {
    "Light Green": LightGreenTheme,
    "Purple": PurpleTheme,
    "Green & Yellow": GreenYellowTheme,
    "Dark": DarkTheme,
    "Theme less": Themeless
}


def apply_theme(app: QApplication, theme_name: str = "Light Green"):
    """Apply a specific theme to the application."""
    theme_class = THEMES.get(theme_name, LightGreenTheme)
    theme_class.apply_theme(app)