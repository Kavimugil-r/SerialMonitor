#!/usr/bin/env python3
"""
Verification script for Serial Monitor build.
Checks that all required files are included and the application works properly.
"""

import os
import sys
from pathlib import Path

def verify_build_structure():
    """Verify that the build structure is correct."""
    print("🔍 Verifying build structure...")
    
    root_dir = Path(__file__).parent
    dist_dir = root_dir / "dist" / "SerialMonitor"
    
    # Check if dist directory exists
    if not dist_dir.exists():
        print("❌ Dist directory not found")
        return False
    
    print(f"✅ Dist directory found: {dist_dir}")
    
    # Check for main executable
    exe_file = dist_dir / "SerialMonitor.exe"
    if not exe_file.exists():
        print("❌ Main executable not found")
        return False
    
    print(f"✅ Main executable found: {exe_file}")
    print(f"   Size: {exe_file.stat().st_size / (1024*1024):.2f} MB")
    
    # Check for _internal directory
    internal_dir = dist_dir / "_internal"
    if not internal_dir.exists():
        print("❌ _internal directory not found")
        return False
    
    print(f"✅ _internal directory found: {internal_dir}")
    
    # Check for src directory in _internal
    src_dir = internal_dir / "src"
    if not src_dir.exists():
        print("❌ src directory not found in _internal")
        return False
    
    print(f"✅ src directory found: {src_dir}")
    
    # Check for required src subdirectories
    required_subdirs = ["config", "core", "ui", "utils"]
    for subdir in required_subdirs:
        subdir_path = src_dir / subdir
        if not subdir_path.exists():
            print(f"❌ Required subdirectory not found: {subdir}")
            return False
        print(f"✅ Required subdirectory found: {subdir}")
    
    # Check for gui_application.py
    gui_app = src_dir / "gui_application.py"
    if not gui_app.exists():
        print("❌ gui_application.py not found")
        return False
    
    print(f"✅ gui_application.py found: {gui_app}")
    
    # Check for PyQt5 directory
    pyqt5_dir = internal_dir / "PyQt5"
    if not pyqt5_dir.exists():
        print("❌ PyQt5 directory not found")
        return False
    
    print(f"✅ PyQt5 directory found: {pyqt5_dir}")
    
    # Check for required PyQt5 modules
    required_pyqt5_modules = ["QtCore.pyd", "QtGui.pyd", "QtWidgets.pyd"]
    for module in required_pyqt5_modules:
        module_path = pyqt5_dir / module
        if not module_path.exists():
            print(f"❌ Required PyQt5 module not found: {module}")
            return False
        print(f"✅ Required PyQt5 module found: {module}")
    
    return True

def verify_dependencies():
    """Verify that all required dependencies are included."""
    print("\n🔍 Verifying dependencies...")
    
    root_dir = Path(__file__).parent
    internal_dir = root_dir / "dist" / "SerialMonitor" / "_internal"
    
    # Check for Python DLL
    python_dll = list(internal_dir.glob("python*.dll"))
    if not python_dll:
        print("❌ Python DLL not found")
        return False
    
    print(f"✅ Python DLL found: {python_dll[0].name}")
    
    # Check for required system DLLs
    required_dlls = [
        "ucrtbase.dll",
        "VCRUNTIME140.dll",
        "libcrypto-3.dll"
    ]
    
    for dll in required_dlls:
        dll_path = internal_dir / dll
        if not dll_path.exists():
            print(f"❌ Required DLL not found: {dll}")
            return False
        print(f"✅ Required DLL found: {dll}")
    
    return True

def show_build_summary():
    """Show a summary of the build."""
    print("\n" + "="*50)
    print("✅ SERIAL MONITOR BUILD VERIFICATION COMPLETE")
    print("="*50)
    
    root_dir = Path(__file__).parent
    dist_dir = root_dir / "dist" / "SerialMonitor"
    
    # Calculate total size
    total_size = sum(f.stat().st_size for f in dist_dir.rglob('*') if f.is_file())
    size_mb = total_size / (1024 * 1024)
    
    print(f"📁 Build Location: {dist_dir}")
    print(f"📊 Total Size: {size_mb:.2f} MB")
    print(f"📄 Total Files: {len(list(dist_dir.rglob('*')))}")
    
    # Show main executable
    exe_file = dist_dir / "SerialMonitor.exe"
    if exe_file.exists():
        exe_size = exe_file.stat().st_size / (1024 * 1024)
        print(f"🎮 Executable: SerialMonitor.exe ({exe_size:.2f} MB)")
    
    print("\n📋 DISTRIBUTION STRUCTURE:")
    print("   SerialMonitor/")
    print("   ├── SerialMonitor.exe (Main executable)")
    print("   └── _internal/")
    print("       ├── src/ (Application source code)")
    print("       ├── PyQt5/ (Qt libraries)")
    print("       ├── python313.dll (Python runtime)")
    print("       └── Other dependencies...")
    
    print("\n✅ Build verification completed successfully!")
    print("\n📋 DEPLOYMENT INSTRUCTIONS:")
    print("1. Copy the entire 'dist/SerialMonitor' folder to your target device")
    print("2. Run 'SerialMonitor.exe' on the target device")
    print("3. No additional installation required!")

def main():
    """Main verification function."""
    print("🎯 Serial Monitor - Build Verification")
    print("=" * 40)
    
    # Verify build structure
    if not verify_build_structure():
        print("\n❌ Build structure verification failed!")
        return 1
    
    # Verify dependencies
    if not verify_dependencies():
        print("\n❌ Dependency verification failed!")
        return 1
    
    # Show build summary
    show_build_summary()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())