#!/usr/bin/env python3
"""
WhatsApp Email Notifier Setup Script
Helps users set up the system quickly
"""

import os
import shutil
import subprocess
import sys

def check_node_installed():
    """Check if Node.js is installed"""
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Node.js is installed: {result.stdout.strip()}")
            return True
        else:
            print("❌ Node.js is not installed")
            return False
    except FileNotFoundError:
        print("❌ Node.js is not installed")
        return False

def install_node_dependencies():
    """Install Node.js dependencies"""
    try:
        print("📦 Installing Node.js dependencies...")
        result = subprocess.run(['npm', 'install'], check=True)
        print("✅ Node.js dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install Node.js dependencies")
        return False
    except FileNotFoundError:
        print("❌ npm not found. Please install Node.js first.")
        return False

def install_python_dependencies():
    """Install Python dependencies"""
    try:
        print("🐍 Installing Python dependencies...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'requests'], check=True)
        print("✅ Python dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install Python dependencies")
        return False

def setup_config():
    """Set up configuration file"""
    if not os.path.exists('config.py'):
        if os.path.exists('config.sample.py'):
            shutil.copy('config.sample.py', 'config.py')
            print("✅ Created config.py from sample")
            print("⚠️  IMPORTANT: Edit config.py with your credentials!")
            return True
        else:
            print("❌ config.sample.py not found")
            return False
    else:
        print("✅ config.py already exists")
        return True

def main():
    """Main setup function"""
    print("🚀 WhatsApp Email Notifier Setup")
    print("=" * 40)
    
    # Check Node.js
    if not check_node_installed():
        print("\n📥 Please install Node.js from: https://nodejs.org/")
        print("   Then run this setup script again.")
        return False
    
    # Install dependencies
    print("\n📦 Installing dependencies...")
    node_ok = install_node_dependencies()
    python_ok = install_python_dependencies()
    
    if not (node_ok and python_ok):
        print("\n❌ Dependency installation failed")
        return False
    
    # Setup config
    print("\n⚙️ Setting up configuration...")
    config_ok = setup_config()
    
    if not config_ok:
        print("\n❌ Configuration setup failed")
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Edit config.py with your Gmail and WhatsApp details")
    print("2. Run: npm start")
    print("3. Scan QR code with WhatsApp")
    print("4. Run: python WhatsApp_Email_Notifier.py")
    print("\n📖 See README.md for detailed instructions")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        input("\nPress Enter to exit...")
        sys.exit(1)