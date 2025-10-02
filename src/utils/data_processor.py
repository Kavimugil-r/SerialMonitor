"""
Data processing utilities for Serial Monitor application.
Handles text formatting, hex conversion, timestamps, and data validation.
"""

from datetime import datetime
from typing import Union, Optional

try:
    from ..config.settings import TIMESTAMP_FORMAT, TIMESTAMP_PRECISION
except ImportError:
    try:
        from config.settings import TIMESTAMP_FORMAT, TIMESTAMP_PRECISION
    except ImportError:
        TIMESTAMP_FORMAT = "%H:%M:%S.%f"
        TIMESTAMP_PRECISION = -3


class DataProcessor:
    """Handles data formatting and processing for the Serial Monitor."""
    
    @staticmethod
    def format_hex_data(data: bytes) -> str:
        """
        Convert bytes to formatted hex string.
        
        Args:
            data: Raw bytes data
            
        Returns:
            Formatted hex string (e.g., "48 65 6C 6C 6F")
        """
        return ' '.join(f'{b:02X}' for b in data)
    
    @staticmethod
    def format_text_data(data: bytes) -> str:
        """
        Convert bytes to text string with error handling.
        
        Args:
            data: Raw bytes data
            
        Returns:
            Decoded text string
        """
        try:
            return data.decode('utf-8', errors='replace')
        except UnicodeDecodeError:
            return str(data)
    
    @staticmethod
    def add_timestamp(text: str) -> str:
        """
        Add timestamp to text.
        
        Args:
            text: Text to add timestamp to
            
        Returns:
            Text with timestamp prefix
        """
        timestamp = datetime.now().strftime(TIMESTAMP_FORMAT)[:TIMESTAMP_PRECISION]
        return f"[{timestamp}] {text}"
    
    @staticmethod
    def process_display_data(data: bytes, show_hex: bool = False, 
                           show_timestamp: bool = False) -> str:
        """
        Process raw data for display based on user preferences.
        
        Args:
            data: Raw bytes data
            show_hex: Whether to display as hex
            show_timestamp: Whether to add timestamp
            
        Returns:
            Formatted string for display
        """
        if show_hex:
            display_text = DataProcessor.format_hex_data(data)
        else:
            display_text = DataProcessor.format_text_data(data)
        
        if show_timestamp:
            display_text = DataProcessor.add_timestamp(display_text)
            
        return display_text
    
    @staticmethod
    def validate_text_input(text: str) -> bool:
        """
        Validate text input for sending.
        
        Args:
            text: Text to validate
            
        Returns:
            True if valid, False otherwise
        """
        return bool(text and text.strip())
    
    @staticmethod
    def prepare_send_data(text: str, line_ending: str = "") -> bytes:
        """
        Prepare text data for sending over serial.
        
        Args:
            text: Text to send
            line_ending: Line ending to append
            
        Returns:
            Encoded bytes ready for transmission
        """
        if line_ending == "None" or not line_ending.strip():
            text += "\n"  # Force newline if nothing is set
        else:
            # Handle escaped characters
            line_ending = line_ending.replace('\\n', '\n').replace('\\r', '\r')
            text += line_ending
            
        return text.encode('utf-8')