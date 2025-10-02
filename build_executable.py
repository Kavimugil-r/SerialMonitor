#!/usr/bin/env python3
"""
Build script for Serial Monitor application.
Creates a standalone executable folder with all dependencies.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_dependencies():
    """Check if required build dependencies are installed."""
    print("🔍 Checking build dependencies...")
    
    try:
        import PyInstaller
        print(f"✅ PyInstaller {PyInstaller.__version__} found")
    except ImportError:
        print("❌ PyInstaller not found. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✅ PyInstaller installed")
    
    # Check for PyQt5
    try:
        import PyQt5
        print(f"✅ PyQt5 found")
    except ImportError:
        print("❌ PyQt5 not found. Please install: pip install PyQt5")
        return False
        
    # Check for pyserial
    try:
        import serial
        print(f"✅ pyserial found")
    except ImportError:
        print("❌ pyserial not found. Please install: pip install pyserial")
        return False
        
    return True

def clean_previous_build():
    """Clean previous build artifacts."""
    print("🧹 Cleaning previous build artifacts...")
    
    root_dir = Path(__file__).parent
    dist_dir = root_dir / "dist"
    build_dir = root_dir / "build"
    
    if dist_dir.exists():
        shutil.rmtree(dist_dir)
        print("✅ Removed dist directory")
        
    if build_dir.exists():
        shutil.rmtree(build_dir)
        print("✅ Removed build directory")
        
    # Remove spec files
    for spec_file in root_dir.glob("*.spec"):
        spec_file.unlink()
        print(f"✅ Removed {spec_file.name}")
    
    print("✅ Build directories cleaned")

def build_application():
    """Build the application using PyInstaller."""
    print("🔨 Building Serial Monitor application...")
    
    root_dir = Path(__file__).parent
    icon_path = root_dir / "SerialMonitor.ico"
    main_script = root_dir / "main.py"
    
    # Verify files exist
    if not icon_path.exists():
        print(f"❌ Icon file not found: {icon_path}")
        return False
        
    if not main_script.exists():
        print(f"❌ Main script not found: {main_script}")
        return False
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--windowed",  # No console window
        "--name=SerialMonitor",
        f"--icon={icon_path}",
        f"--add-data=src;src",  # Include source directory
        "--hidden-import=PyQt5.sip",
        "--hidden-import=serial",
        "--hidden-import=serial.tools",
        "--hidden-import=serial.tools.list_ports",
        "--clean",
        "--noconfirm",
        f"--distpath={root_dir / 'dist'}",
        f"--workpath={root_dir / 'build'}",
        f"--specpath={root_dir}",
        str(main_script)
    ]
    
    print("Executing PyInstaller command:")
    print(" ".join(cmd))
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=root_dir)
        
        if result.returncode == 0:
            print("✅ Build successful!")
            return True
        else:
            print("❌ Build failed:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Build error: {e}")
        return False

def verify_build():
    """Verify that the build contains all required files."""
    print("🔍 Verifying build...")
    
    root_dir = Path(__file__).parent
    dist_dir = root_dir / "dist" / "SerialMonitor"
    
    if not dist_dir.exists():
        print("❌ Build directory not found")
        return False
    
    # Check for main executable
    exe_file = dist_dir / "SerialMonitor.exe"
    if not exe_file.exists():
        print("❌ Main executable not found")
        return False
    
    print(f"✅ Main executable: {exe_file}")
    print(f"✅ Executable size: {exe_file.stat().st_size / (1024*1024):.2f} MB")
    
    # Check for required directories
    required_dirs = ["src"]
    for dir_name in required_dirs:
        dir_path = dist_dir / dir_name
        if not dir_path.exists():
            print(f"❌ Required directory not found: {dir_name}")
            return False
        print(f"✅ Required directory: {dir_name}")
    
    # Check for Qt libraries
    qt_dlls = list(dist_dir.glob("Qt5*.dll"))
    if not qt_dlls:
        print("❌ Qt DLLs not found")
        return False
    print(f"✅ Qt DLLs: {len(qt_dlls)} files found")
    
    # Check for Python DLL
    python_dll = dist_dir / "python3*.dll"
    python_dlls = list(dist_dir.glob("python3*.dll"))
    if not python_dlls:
        print("❌ Python DLL not found")
        return False
    print(f"✅ Python DLL: {python_dlls[0].name}")
    
    return True

def show_build_info():
    """Show information about the created build."""
    print("\n" + "="*50)
    print("🚀 SERIAL MONITOR BUILD COMPLETE")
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
    
    # Show icon
    ico_file = dist_dir / "SerialMonitor.ico"
    if ico_file.exists():
        print("🎨 Application Icon: Included")
    
    print("\n📋 DEPLOYMENT INSTRUCTIONS:")
    print("1. Copy the entire 'dist/SerialMonitor' folder to your target device")
    print("2. Run 'SerialMonitor.exe' on the target device")
    print("3. No additional installation required!")
    
    print("\n✅ Build process completed successfully!")

def main():
    """Main build function."""
    print("🎯 Serial Monitor - Build System")
    print("=" * 40)
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Dependency check failed!")
        return 1
    
    # Clean previous builds
    clean_previous_build()
    
    # Build application
    if not build_application():
        print("❌ Build failed!")
        return 1
    
    # Verify build
    if not verify_build():
        print("❌ Build verification failed!")
        return 1
    
    # Show build info
    show_build_info()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())