"""
Quick Fix Setup for Python 3.12+
Handles distutils and compatibility issues
"""

import subprocess
import sys

def main():
    print("=" * 60)
    print("Chemical Equipment Visualizer - Python 3.12+ Quick Fix")
    print("=" * 60)
    print()
    
    # Check Python version
    if sys.version_info >= (3, 12):
        print(f"✅ Python {sys.version.split()[0]} detected (3.12+)")
        print("   Using compatibility mode...")
    else:
        print(f"ℹ️  Python {sys.version.split()[0]} detected")
    
    print()
    print("📦 Step 1: Updating pip, setuptools, and wheel...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", 
            "--upgrade", "pip", "setuptools", "wheel"
        ])
        print("✅ Core tools updated")
    except subprocess.CalledProcessError as e:
        print(f"⚠️  Warning: Could not update tools: {e}")
    
    print()
    print("📦 Step 2: Installing packages (flexible versions)...")
    
    packages = [
        ("PyQt5", "PyQt5 GUI framework"),
        ("matplotlib", "Charting library"),
        ("pandas", "Data processing"),
        ("requests", "HTTP client"),
        ("numpy", "Numerical computing")
    ]
    
    successful = []
    failed = []
    
    for package, description in packages:
        try:
            print(f"   Installing {package} ({description})...")
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", 
                package, "--upgrade"
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            successful.append(package)
            print(f"   ✅ {package} installed")
        except subprocess.CalledProcessError:
            failed.append(package)
            print(f"   ❌ {package} failed")
    
    print()
    print("=" * 60)
    print("Installation Summary")
    print("=" * 60)
    print(f"✅ Successfully installed: {len(successful)}/{len(packages)}")
    if successful:
        for pkg in successful:
            print(f"   • {pkg}")
    
    if failed:
        print(f"\n❌ Failed to install: {len(failed)}")
        for pkg in failed:
            print(f"   • {pkg}")
        print("\n⚠️  Troubleshooting:")
        print("   1. Try installing failed packages manually:")
        for pkg in failed:
            print(f"      pip install {pkg}")
        print("   2. Check your internet connection")
        print("   3. Try using a VPN if packages are blocked")
        print("   4. Consider using Python 3.11 if issues persist")
    else:
        print("\n✅ All packages installed successfully!")
        print("\n🚀 You can now run the application:")
        print("   python main.py")
        print()
        
        # Verify imports
        print("Verifying installations...")
        all_ok = True
        for package, _ in packages:
            module_name = package.lower()
            if module_name == "pyqt5":
                module_name = "PyQt5.QtWidgets"
            try:
                __import__(module_name)
                print(f"   ✅ {package} imports correctly")
            except ImportError:
                print(f"   ❌ {package} import failed")
                all_ok = False
        
        if all_ok:
            print("\n🎉 Setup complete! Everything is working!")
        else:
            print("\n⚠️  Some packages installed but cannot be imported")
            print("   Try restarting your terminal/virtual environment")
    
    print()

if __name__ == "__main__":
    main()
