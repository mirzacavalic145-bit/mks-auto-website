@echo off
REM DealerCenter Integration Setup for Windows
echo 🚗 MKS Auto Sales - DealerCenter.com Integration Setup
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Run the setup script
python setup_dealercenter.py

if errorlevel 1 (
    echo.
    echo ❌ Setup failed
) else (
    echo.
    echo 🎉 Setup complete!
    echo.
    echo Next steps:
    echo 1. Edit .env with your DealerCenter credentials
    echo 2. Run: python update_dealercenter_inventory.py --test
    echo 3. Run: python update_dealercenter_inventory.py
)

echo.
pause