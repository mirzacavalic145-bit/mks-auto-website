#!/usr/bin/env python3
"""
DealerCenter.com Integration Setup Script
Helps you set up the integration step by step
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and return success"""
    print(f"\n🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print("✅ Success")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python 3.8+ is available"""
    print("🐍 Checking Python version...")
    try:
        result = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
        version = result.stdout.strip()
        print(f"Found: {version}")

        # Check version
        if sys.version_info >= (3, 8):
            print("✅ Python 3.8+ detected")
            return True
        else:
            print("❌ Python 3.8+ required")
            return False
    except Exception as e:
        print(f"❌ Could not check Python version: {e}")
        return False

def setup_virtual_environment():
    """Set up Python virtual environment"""
    if os.path.exists('.venv'):
        print("⚠️  Virtual environment already exists")
        return True

    return run_command("python -m venv .venv", "Creating virtual environment")

def install_dependencies():
    """Install required Python packages"""
    venv_python = os.path.join('.venv', 'Scripts', 'python.exe') if os.name == 'nt' else os.path.join('.venv', 'bin', 'python')

    commands = [
        f'"{venv_python}" -m pip install --upgrade pip',
        f'"{venv_python}" -m pip install -r requirements.txt'
    ]

    for cmd in commands:
        if not run_command(cmd, f"Installing dependencies"):
            return False
    return True

def setup_env_file():
    """Help set up the .env file"""
    env_file = Path('.env')
    example_file = Path('.env.example')

    if env_file.exists():
        print("⚠️  .env file already exists")
        response = input("Do you want to recreate it? (y/N): ").lower().strip()
        if response != 'y':
            return True

    if not example_file.exists():
        print("❌ .env.example file not found")
        return False

    print("\n📝 Setting up .env file...")
    print("You'll need to get these values from your DealerCenter account:")
    print("- DEALER_ID")
    print("- CLIENT_ID")
    print("- CLIENT_SECRET")
    print("- API_BASE_URL (usually https://api.dealercenter.com/v1)")
    print()

    # Copy example to .env
    try:
        with open(example_file, 'r') as src, open(env_file, 'w') as dst:
            dst.write(src.read())
        print("✅ Created .env file from template")
        print("📝 Please edit .env with your actual DealerCenter credentials")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def test_connection():
    """Test the DealerCenter API connection"""
    venv_python = os.path.join('.venv', 'Scripts', 'python.exe') if os.name == 'nt' else os.path.join('.venv', 'bin', 'python')

    print("\n🧪 Testing DealerCenter connection...")
    return run_command(f'"{venv_python}" update_dealercenter_inventory.py --test', "Testing API connection")

def run_initial_sync():
    """Run initial inventory sync"""
    venv_python = os.path.join('.venv', 'Scripts', 'python.exe') if os.name == 'nt' else os.path.join('.venv', 'bin', 'python')

    print("\n📊 Running initial inventory sync...")
    return run_command(f'"{venv_python}" update_dealercenter_inventory.py', "Syncing inventory from DealerCenter")

def main():
    """Main setup process"""
    print("🚗 MKS Auto Sales - DealerCenter.com Integration Setup")
    print("=" * 60)

    steps = [
        ("Check Python version", check_python_version),
        ("Set up virtual environment", setup_virtual_environment),
        ("Install dependencies", install_dependencies),
        ("Set up environment file", setup_env_file),
    ]

    for step_name, step_func in steps:
        print(f"\n📋 Step: {step_name}")
        if not step_func():
            print(f"\n❌ Setup failed at: {step_name}")
            print("Please fix the issue and run this script again")
            return False

    print("\n🎉 Basic setup complete!")
    print("\nNext steps:")
    print("1. Edit .env with your DealerCenter credentials")
    print("2. Test the connection: python update_dealercenter_inventory.py --test")
    print("3. Run initial sync: python update_dealercenter_inventory.py")
    print("4. Set up automated updates (see DEALERCENTER_INTEGRATION.md)")

    # Ask if they want to test now
    if input("\nTest connection now? (y/N): ").lower().strip() == 'y':
        if test_connection():
            if input("Run initial inventory sync? (y/N): ").lower().strip() == 'y':
                run_initial_sync()

    print("\n📖 See DEALERCENTER_INTEGRATION.md for complete setup instructions")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)