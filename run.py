#!/usr/bin/env python3
"""
Launch script for Code Editor IDE
Provides a simple way to start the IDE with proper error handling
"""

import sys
import os
import traceback
from pathlib import Path

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_packages = [
        'tkinter',
        'google.generativeai',
        'requests',
        'PIL',
        'pygments',
        'dotenv'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'tkinter':
                import tkinter
            elif package == 'google.generativeai':
                import google.generativeai
            elif package == 'requests':
                import requests
            elif package == 'PIL':
                import PIL
            elif package == 'pygments':
                import pygments
            elif package == 'dotenv':
                import dotenv
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\nPlease install missing packages using:")
        print("pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies are installed")
    return True

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_files():
    """Check if all required files exist"""
    required_files = [
        'main.py',
        'src/__init__.py',
        'src/editor.py',
        'src/ai_integration.py',
        'src/file_manager.py',
        'src/settings.py',
        'src/theme_manager.py',
        'src/project_manager.py',
        'src/debugger.py',
        'src/terminal.py',
        'src/extensions.py'
    ]
    
    missing_files = []
    
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print("❌ Missing required files:")
        for file_path in missing_files:
            print(f"   - {file_path}")
        return False
    
    print("✅ All required files are present")
    return True

def setup_environment():
    """Setup environment for the IDE"""
    # Create necessary directories
    directories = ['extensions']
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    
    # Create .env file if it doesn't exist
    if not os.path.exists('.env'):
        with open('.env', 'w') as f:
            f.write("# Code Editor IDE Environment Variables\n")
            f.write("# Add your Gemini API key here:\n")
            f.write("# GEMINI_API_KEY=your_api_key_here\n")
        print("📝 Created .env file (add your Gemini API key for AI features)")
    
    print("✅ Environment setup complete")

def main():
    """Main launch function"""
    print("🚀 Code Editor IDE Launcher")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return 1
    
    # Check dependencies
    if not check_dependencies():
        return 1
    
    # Check files
    if not check_files():
        return 1
    
    # Setup environment
    setup_environment()
    
    print("\n🎯 Starting Code Editor IDE...")
    print("=" * 40)
    
    try:
        # Import and run the main application
        from main import CodeEditorIDE
        
        app = CodeEditorIDE()
        app.run()
        
    except KeyboardInterrupt:
        print("\n👋 IDE closed by user")
        return 0
        
    except Exception as e:
        print(f"\n❌ Error starting IDE: {e}")
        print("\nFull error details:")
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code) 