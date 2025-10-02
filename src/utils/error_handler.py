"""
Error handling system for Serial Monitor application.
Provides robust error handling that doesn't crash the application.
"""

import sys
import traceback
import logging
from typing import Optional, Callable, Any
from functools import wraps
from PyQt5.QtWidgets import QMessageBox, QWidget
from PyQt5.QtCore import QObject, pyqtSignal


class ErrorHandler(QObject):
    """Centralized error handling system."""
    
    # Signal emitted when an error occurs
    error_occurred = pyqtSignal(str, str)  # error_type, error_message
    
    def __init__(self):
        super().__init__()
        self.setup_logging()
        self.parent_widget: Optional[QWidget] = None
        
    def setup_logging(self):
        """Setup logging configuration."""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('serial_monitor.log'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def set_parent_widget(self, parent: QWidget):
        """Set the parent widget for error dialogs."""
        self.parent_widget = parent
    
    def handle_error(self, error: Exception, context: str = "", 
                    show_dialog: bool = True) -> bool:
        """
        Handle an error gracefully.
        
        Args:
            error: The exception that occurred
            context: Context where the error occurred
            show_dialog: Whether to show error dialog to user
            
        Returns:
            True if error was handled, False if critical
        """
        error_type = type(error).__name__
        error_message = str(error)
        
        # Log the error
        if context:
            log_message = f"{context}: {error_type} - {error_message}"
        else:
            log_message = f"{error_type} - {error_message}"
        
        self.logger.error(log_message)
        self.logger.debug(traceback.format_exc())
        
        # Emit signal
        self.error_occurred.emit(error_type, error_message)
        
        # Show dialog if requested
        if show_dialog and self.parent_widget:
            self.show_error_dialog(error_type, error_message, context)
        
        # Determine if error is critical
        critical_errors = [
            'SystemExit', 'KeyboardInterrupt', 'MemoryError', 
            'SystemError', 'ImportError'
        ]
        
        return error_type not in critical_errors
    
    def show_error_dialog(self, error_type: str, error_message: str, 
                         context: str = ""):
        """Show error dialog to user."""
        title = f"Error: {error_type}"
        
        if context:
            message = f"An error occurred in {context}:\n\n{error_message}"
        else:
            message = f"An error occurred:\n\n{error_message}"
        
        msg_box = QMessageBox(self.parent_widget)
        msg_box.setIcon(QMessageBox.Warning)
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.setInformativeText("The operation was cancelled, but the application will continue running.")
        msg_box.setStandardButtons(QMessageBox.Ok)
        msg_box.exec_()
    
    def show_warning(self, message: str, title: str = "Warning"):
        """Show warning dialog to user."""
        if self.parent_widget:
            QMessageBox.warning(self.parent_widget, title, message)
        self.logger.warning(f"{title}: {message}")
    
    def show_info(self, message: str, title: str = "Information"):
        """Show info dialog to user."""
        if self.parent_widget:
            QMessageBox.information(self.parent_widget, title, message)
        self.logger.info(f"{title}: {message}")


# Global error handler instance
_error_handler = None

def get_error_handler() -> ErrorHandler:
    """Get the global error handler instance."""
    global _error_handler
    if _error_handler is None:
        _error_handler = ErrorHandler()
    return _error_handler


def safe_execute(context: str = "", show_dialog: bool = True):
    """
    Decorator to safely execute functions with error handling.
    
    Args:
        context: Context description for error reporting
        show_dialog: Whether to show error dialog
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            try:
                return func(*args, **kwargs)
            except Exception as e:
                error_handler = get_error_handler()
                func_context = context or f"{func.__name__}"
                
                if error_handler.handle_error(e, func_context, show_dialog):
                    # Error was handled, return None or appropriate default
                    return None
                else:
                    # Critical error, re-raise
                    raise
        return wrapper
    return decorator


def handle_exception(exc_type, exc_value, exc_traceback):
    """Global exception handler for unhandled exceptions."""
    if issubclass(exc_type, KeyboardInterrupt):
        # Allow KeyboardInterrupt to work normally
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return
    
    error_handler = get_error_handler()
    error_handler.logger.critical(
        "Unhandled exception occurred",
        exc_info=(exc_type, exc_value, exc_traceback)
    )
    
    # Show critical error dialog
    if error_handler.parent_widget:
        msg_box = QMessageBox(error_handler.parent_widget)
        msg_box.setIcon(QMessageBox.Critical)
        msg_box.setWindowTitle("Critical Error")
        msg_box.setText("A critical error occurred in the application.")
        msg_box.setInformativeText(
            f"Error: {exc_type.__name__}\n"
            f"Message: {str(exc_value)}\n\n"
            f"Please check the log file for more details."
        )
        msg_box.setStandardButtons(QMessageBox.Ok)
        msg_box.exec_()


# Set global exception handler
sys.excepthook = handle_exception