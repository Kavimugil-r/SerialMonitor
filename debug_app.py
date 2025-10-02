#!/usr/bin/env python3
"""
Debug script to run the Serial Monitor application with detailed error output.
"""

import sys
import os
import traceback
from pathlib import Path

# Add the src directory to the Python path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))

def main():
    """Main debug function."""
    print("🔍 Debugging Serial Monitor Application")
    print("=" * 40)
    
    try:
        print("Checking Python version...")
        print(f"Python version: {sys.version}")
        
        print("\nChecking dependencies...")
        # Check PyQt5
        try:
            import PyQt5
            print("✅ PyQt5 found")
        except ImportError as e:
            print(f"❌ PyQt5 not found: {e}")
            return 1
            
        # Check pyserial
        try:
            import serial
            print("✅ pyserial found")
        except ImportError as e:
            print(f"❌ pyserial not found: {e}")
            return 1
        
        print("\nImporting GUI application...")
        from src.gui_application import SerialMonitorGUI, QApplication
        print("✅ GUI application imported successfully")
        
        print("\nCreating QApplication...")
        app = QApplication(sys.argv)
        print("✅ QApplication created successfully")
        
        print("\nCreating SerialMonitorGUI...")
        window = SerialMonitorGUI()
        print("✅ SerialMonitorGUI created successfully")
        
        print("\nShowing window...")
        window.show()
        print("✅ Window shown successfully")
        
        print("\n🎉 Application started successfully!")
        print("Entering event loop...")
        return app.exec_()
        
    except Exception as e:
        print(f"❌ Error occurred: {e}")
        print("Traceback:")
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())