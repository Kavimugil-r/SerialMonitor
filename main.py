#!/usr/bin/env python3
"""
Serial Monitor - Professional Edition
Main entry point for the advanced serial communication tool.
"""

import sys
import os
from pathlib import Path
import tempfile
import hashlib

# Add the src directory to the Python path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))


def validate_environment():
    """Validate the runtime environment and dependencies."""
    try:
        # Check Python version
        if sys.version_info < (3, 7):
            print("Error: Python 3.7 or higher is required")
            print(f"Current version: {sys.version}")
            return False
        
        # Check PyQt5 availability
        try:
            import PyQt5
            gui_available = True
        except ImportError:
            gui_available = False
            print("Error: PyQt5 not available, GUI mode required")
            print("Install with: pip install PyQt5")
            return False
        
        # Check pyserial availability
        try:
            import serial
        except ImportError:
            print("Error: pyserial not available")
            print("Install with: pip install pyserial")
            return False
        
        return True, gui_available
        
    except Exception as e:
        print(f"Environment validation failed: {e}")
        return False, False


def main():
    """Main entry point for GUI-only mode."""
    try:
        # Validate environment
        validation_result = validate_environment()
        if validation_result is False:
            return 1
        
        env_ok, gui_available = validation_result
        if not env_ok:
            return 1
            
        # GUI mode is now the only supported mode
        if not gui_available:
            print("Error: PyQt5 not available, GUI mode required")
            print("Install with: pip install PyQt5")
            return 1
        
        print("Starting Serial Monitor GUI...")
        try:
            # Import and run the consolidated GUI
            from src.gui_application import main as gui_main
            return gui_main()
        except ImportError as e:
            print(f"GUI import error: {e}")
            return 1
        
    except KeyboardInterrupt:
        print("\nInterrupted by user")
        return 0
    except Exception as e:
        print(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)