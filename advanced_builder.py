#!/usr/bin/env python3
"""
Advanced Build System for Serial Monitor
Supports multiple deployment types with DLL separation.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path


class BuildManager:
    """Advanced build system with multiple deployment options."""
    
    def __init__(self):
        self.root_dir = Path(__file__).parent
        self.dist_dir = self.root_dir / "dist"
        self.build_dir = self.root_dir / "build"
        
    def clean_build_dirs(self):
        """Clean previous build artifacts."""
        print("🧹 Cleaning previous build artifacts...")
        
        if self.dist_dir.exists():
            shutil.rmtree(self.dist_dir)
        if self.build_dir.exists():
            shutil.rmtree(self.build_dir)
            
        print("✅ Build directories cleaned")
    
    def check_dependencies(self):
        """Check if all required dependencies are installed."""
        print("🔍 Checking dependencies...")
        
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
    
    def build_distributed(self):
        """Build distributed version with separate DLLs."""
        print("🔨 Building distributed version...")
        
        cmd = [
            "pyinstaller",
            "--windowed",
            "--name=SerialMonitor",
            f"--icon={self.root_dir}/SerialMonitor.ico",
            f"--add-data={self.root_dir}/src;src",
            "--hidden-import=PyQt5.sip",
            f"--distpath={self.dist_dir}",
            f"--workpath={self.build_dir}",
            f"--specpath={self.root_dir}",
            str(self.root_dir / "main.py")
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Distributed build successful!")
            self._show_build_info("SerialMonitor", "distributed")
            return True
        else:
            print("❌ Build failed:")
            print(result.stderr)
            return False
    
    def build_lightweight(self):
        """Build lightweight version with minimal dependencies."""
        print("🪶 Building lightweight version...")
        
        cmd = [
            "pyinstaller",
            "--windowed",
            "--name=SerialMonitor_Lite",
            f"--icon={self.root_dir}/SerialMonitor.ico",
            f"--add-data={self.root_dir}/src;src",
            "--exclude-module=matplotlib",
            "--exclude-module=numpy",
            "--exclude-module=scipy",
            "--exclude-module=pandas",
            "--exclude-module=PIL",
            "--exclude-module=tkinter",
            "--hidden-import=PyQt5.sip",
            f"--distpath={self.dist_dir}",
            f"--workpath={self.build_dir}",
            f"--specpath={self.root_dir}",
            str(self.root_dir / "main.py")
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Lightweight build successful!")
            self._show_build_info("SerialMonitor_Lite", "lightweight")
            return True
        else:
            print("❌ Build failed:")
            print(result.stderr)
            return False
    
    def build_portable(self):
        """Build portable version with system-independent libraries."""
        print("📦 Building portable version...")
        
        cmd = [
            "pyinstaller",
            "--windowed",
            "--name=SerialMonitor_Portable",
            f"--icon={self.root_dir}/SerialMonitor.ico",
            f"--add-data={self.root_dir}/src;src",
            "--hidden-import=PyQt5.sip",
            "--clean",
            "--noconfirm",
            f"--distpath={self.dist_dir}",
            f"--workpath={self.build_dir}",
            f"--specpath={self.root_dir}",
            str(self.root_dir / "main.py")
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Portable build successful!")
            self._show_build_info("SerialMonitor_Portable", "portable")
            return True
        else:
            print("❌ Build failed:")
            print(result.stderr)
            return False
    
    def _show_build_info(self, build_name, build_type):
        """Show information about the created build."""
        build_path = self.dist_dir / build_name
        
        if not build_path.exists():
            print(f"❌ Build directory not found: {build_path}")
            return
            
        # Calculate size
        total_size = sum(f.stat().st_size for f in build_path.rglob('*') if f.is_file())
        size_mb = total_size / (1024 * 1024)
        
        print(f"\n📊 BUILD INFORMATION:")
        print(f"   Type: {build_type.title()}")
        print(f"   Location: {build_path}")
        print(f"   Size: {size_mb:.2f} MB")
        print(f"   Files: {len(list(build_path.rglob('*')))}")
        
        # List main components
        exe_file = build_path / f"{build_name}.exe"
        if exe_file.exists():
            exe_size = exe_file.stat().st_size / (1024 * 1024)
            print(f"   Executable: {exe_size:.2f} MB")
            
        # Count DLL files
        dll_files = list(build_path.glob("*.dll"))
        if dll_files:
            dll_size = sum(f.stat().st_size for f in dll_files) / (1024 * 1024)
            print(f"   DLL files: {len(dll_files)} files ({dll_size:.2f} MB)")
            
        print(f"\n📁 DEPLOYMENT:")
        print(f"   Copy entire '{build_name}' folder to target system")
        print(f"   Run: {build_name}.exe")
        print(f"   No installation required!")
    
    def show_menu(self):
        """Show build options menu."""
        print("""
🚀 Serial Monitor - Advanced Build System

Choose build type:
1. 📦 Distributed (Recommended) - Separate DLLs, faster startup
2. 🪶 Lightweight - Minimal size, excluded unused modules
3. 📱 Portable - Maximum compatibility, system-independent
4. 🧹 Clean build directories
5. ❌ Exit

""")
    
    def run(self):
        """Run the build system."""
        print("🎯 Serial Monitor - Advanced Build System")
        print("=" * 50)
        
        if not self.check_dependencies():
            print("❌ Dependency check failed!")
            return
            
        while True:
            self.show_menu()
            choice = input("Select option (1-5): ").strip()
            
            if choice == "1":
                self.clean_build_dirs()
                self.build_distributed()
            elif choice == "2":
                self.clean_build_dirs()
                self.build_lightweight()
            elif choice == "3":
                self.clean_build_dirs()
                self.build_portable()
            elif choice == "4":
                self.clean_build_dirs()
            elif choice == "5":
                print("👋 Build system exited")
                break
            else:
                print("❌ Invalid option. Please choose 1-5.")
                
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    builder = BuildManager()
    builder.run()