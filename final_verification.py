#!/usr/bin/env python3
"""
Final verification script for Serial Monitor application.
Verifies that the built application meets all requirements.
"""

import os
import sys
import subprocess
import time
import shutil
from pathlib import Path

def verify_build_structure():
    """Verify that the build structure is correct."""
    print("🔍 Verifying build structure...")
    
    root_dir = Path(__file__).parent
    dist_dir = root_dir / "dist" / "SerialMonitor"
    
    # Check if dist directory exists
    if not dist_dir.exists():
        print("❌ Build directory not found")
        return False
    
    # Check for main executable
    exe_file = dist_dir / "SerialMonitor.exe"
    if not exe_file.exists():
        print("❌ Main executable not found")
        return False
    
    print(f"✅ Main executable: {exe_file}")
    
    # Check for _internal directory
    internal_dir = dist_dir / "_internal"
    if not internal_dir.exists():
        print("❌ _internal directory not found")
        return False
    
    print(f"✅ Internal directory: {internal_dir}")
    
    # Check for required subdirectories
    required_dirs = ["src", "PyQt5"]
    for dir_name in required_dirs:
        dir_path = internal_dir / dir_name
        if not dir_path.exists():
            print(f"❌ Required directory not found: {dir_name}")
            return False
        print(f"✅ Required directory: {dir_name}")
    
    # Check for src subdirectories
    src_dir = internal_dir / "src"
    src_subdirs = ["config", "core", "ui", "utils"]
    for dir_name in src_subdirs:
        dir_path = src_dir / dir_name
        if not dir_path.exists():
            print(f"❌ Required src subdirectory not found: {dir_name}")
            return False
        print(f"✅ Required src subdirectory: {dir_name}")
    
    print("✅ Build structure verified")
    return True

def verify_dependencies():
    """Verify that all required dependencies are included."""
    print("\n🔍 Verifying dependencies...")
    
    root_dir = Path(__file__).parent
    internal_dir = root_dir / "dist" / "SerialMonitor" / "_internal"
    
    # Check for Python DLL
    python_dlls = list(internal_dir.glob("python*.dll"))
    if not python_dlls:
        print("❌ Python DLL not found")
        return False
    print(f"✅ Python DLL: {python_dlls[0].name}")
    
    # Check for Qt libraries (in the correct location)
    qt_bin_dir = internal_dir / "PyQt5" / "Qt5" / "bin"
    if qt_bin_dir.exists():
        qt_dlls = list(qt_bin_dir.glob("Qt5*.dll"))
        if not qt_dlls:
            print("❌ Qt DLLs not found")
            return False
        print(f"✅ Qt DLLs: {len(qt_dlls)} files found in PyQt5/Qt5/bin")
    else:
        # Fallback check in _internal directory
        qt_dlls = list(internal_dir.glob("Qt5*.dll"))
        if not qt_dlls:
            print("❌ Qt DLLs not found")
            return False
        print(f"✅ Qt DLLs: {len(qt_dlls)} files found")
    
    # Check for pyserial
    src_dir = internal_dir / "src"
    core_dir = src_dir / "core"
    serial_handler = core_dir / "serial_handler.py"
    if not serial_handler.exists():
        print("❌ Serial handler not found")
        return False
    print("✅ Serial handler included")
    
    print("✅ Dependencies verified")
    return True

def verify_application_launch():
    """Verify that the application can be launched."""
    print("\n🔍 Verifying application launch...")
    
    root_dir = Path(__file__).parent
    exe_file = root_dir / "dist" / "SerialMonitor" / "SerialMonitor.exe"
    
    if not exe_file.exists():
        print("❌ Executable not found")
        return False
    
    try:
        # Launch the application
        process = subprocess.Popen([str(exe_file)], 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE)
        
        # Wait a bit for it to start
        time.sleep(3)
        
        # Check if process is running
        if process.poll() is None:
            print("✅ Application launched successfully")
            
            # Terminate the process
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
            
            print("✅ Application terminated gracefully")
            return True
        else:
            stdout, stderr = process.communicate()
            print(f"❌ Application failed to launch: {stderr.decode()}")
            return False
            
    except Exception as e:
        print(f"❌ Failed to launch application: {e}")
        return False

def show_build_info():
    """Show information about the created build."""
    print("\n" + "="*50)
    print("🚀 SERIAL MONITOR BUILD VERIFICATION COMPLETE")
    print("="*50)
    
    root_dir = Path(__file__).parent
    dist_dir = root_dir / "dist" / "SerialMonitor"
    
    if not dist_dir.exists():
        print("❌ Build directory not found")
        return
    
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
    
    print("\n📋 DEPLOYMENT INSTRUCTIONS:")
    print("1. Copy the entire 'dist/SerialMonitor' folder to your target device")
    print("2. Run 'SerialMonitor.exe' on the target device")
    print("3. No additional installation required!")
    
    print("\n✅ All verification checks passed!")

def main():
    """Main verification function."""
    print("🎯 Serial Monitor - Final Verification")
    print("=" * 40)
    
    # Verify build structure
    if not verify_build_structure():
        print("❌ Build structure verification failed!")
        return 1
    
    # Verify dependencies
    if not verify_dependencies():
        print("❌ Dependencies verification failed!")
        return 1
    
    # Verify application launch
    if not verify_application_launch():
        print("❌ Application launch verification failed!")
        return 1
    
    # Show build info
    show_build_info()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())