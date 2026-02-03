"""
Setup script for Chemical Equipment Visualizer Desktop Application
"""

import subprocess
import sys
import os

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error: Failed to install packages")
        return False

def verify_backend():
    """Verify backend is accessible"""
    print("\n🔍 Checking backend connection...")
    try:
        import requests
        response = requests.get("http://127.0.0.1:8000/api/", timeout=5)
        print("✅ Backend is accessible")
        return True
    except Exception as e:
        print("⚠️  Warning: Cannot connect to backend")
        print(f"   Error: {str(e)}")
        print("   Make sure Django backend is running at http://127.0.0.1:8000")
        return False

def create_sample_csv():
    """Create a sample CSV file for testing"""
    print("\n📄 Creating sample CSV file...")
    
    sample_data = """Equipment Name,Type,Flowrate,Pressure,Temperature
Pump-1,Pump,120,5.2,110
Pump-2,Pump,115,5.0,108
Compressor-1,Compressor,95,8.4,95
Compressor-2,Compressor,100,8.8,98
Valve-1,Valve,60,4.1,105
Valve-2,Valve,65,4.3,107
Heat-Exchanger-1,Heat Exchanger,150,6.5,130
Heat-Exchanger-2,Heat Exchanger,155,6.8,135
Reactor-1,Reactor,80,12.3,200
Reactor-2,Reactor,85,12.8,205
Turbine-1,Turbine,200,15.2,180
Turbine-2,Turbine,205,15.5,185
Mixer-1,Mixer,90,3.2,75
Mixer-2,Mixer,95,3.5,78
Separator-1,Separator,110,7.1,120"""

    try:
        with open("sample_equipment_data.csv", "w") as f:
            f.write(sample_data)
        print("✅ Sample CSV created: sample_equipment_data.csv")
        return True
    except Exception as e:
        print(f"❌ Error creating sample file: {str(e)}")
        return False

def main():
    """Main setup function"""
    print("=" * 60)
    print("Chemical Equipment Visualizer - Desktop Setup")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n❌ Setup failed: Could not install requirements")
        sys.exit(1)
    
    # Verify backend
    backend_ok = verify_backend()
    
    # Create sample CSV
    create_sample_csv()
    
    # Final message
    print("\n" + "=" * 60)
    print("✅ Setup completed!")
    print("=" * 60)
    
    if backend_ok:
        print("\n🚀 You can now run the application:")
        print("   python main.py")
    else:
        print("\n⚠️  Setup completed with warnings:")
        print("   1. Start the Django backend first:")
        print("      cd ../backend")
        print("      python manage.py runserver")
        print("   2. Then run the desktop app:")
        print("      python main.py")
    
    print("\n📖 For more information, see DESKTOP_README.md")
    print()

if __name__ == "__main__":
    main()
