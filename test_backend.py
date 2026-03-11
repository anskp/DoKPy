#!/usr/bin/env python3
"""
Test script to verify the backend implementation works correctly
"""

import os
import sys
import subprocess
import time
from pathlib import Path

def test_dependencies():
    """Test that all required dependencies are installed"""
    print("Testing dependencies...")
    
    # Check if required Python packages are installed
    required_packages = ['fastapi', 'uvicorn', 'google.generativeai', 'jinja2', 'weasyprint']
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package} is installed")
        except ImportError:
            print(f"✗ {package} is NOT installed")
            return False
    
    # Check if Mermaid CLI is installed
    try:
        result = subprocess.run(['mmdc', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ Mermaid CLI is installed")
        else:
            print("⚠ Mermaid CLI is NOT installed (required for diagram generation)")
    except FileNotFoundError:
        print("⚠ Mermaid CLI is NOT installed (required for diagram generation)")
    
    return True

def test_structure():
    """Test that all required files and directories exist"""
    print("\nTesting project structure...")
    
    # Check required directories
    required_dirs = [
        'backend',
        'backend/templates',
        'backend/generated',
        'DoKPy/src/components',
        'DoKPy/src/pages'
    ]
    
    for dir_path in required_dirs:
        if os.path.isdir(dir_path):
            print(f"✓ {dir_path} exists")
        else:
            print(f"✗ {dir_path} does not exist")
            return False
    
    # Check required files
    required_files = [
        'backend/main.py',
        'backend/gemini_service.py',
        'backend/mermaid_service.py',
        'backend/pdf_service.py',
        'backend/templates/document.html',
        'DoKPy/src/components/GeneratorForm.jsx',
        'DoKPy/src/pages/Home.jsx',
        'DoKPy/src/App.jsx',
        'README.md',
        'backend/requirements.txt'
    ]
    
    for file_path in required_files:
        if os.path.isfile(file_path):
            print(f"✓ {file_path} exists")
        else:
            print(f"✗ {file_path} does not exist")
            return False
    
    return True

def test_backend_imports():
    """Test that all backend modules can be imported"""
    print("\nTesting backend imports...")
    
    try:
        from backend.gemini_service import generate_document
        print("✓ gemini_service imported successfully")
    except Exception as e:
        print(f"✗ Failed to import gemini_service: {e}")
        return False
    
    try:
        from backend.mermaid_service import render_mermaid
        print("✓ mermaid_service imported successfully")
    except Exception as e:
        print(f"✗ Failed to import mermaid_service: {e}")
        return False
    
    try:
        from backend.pdf_service import create_pdf
        print("✓ pdf_service imported successfully")
    except Exception as e:
        print(f"✗ Failed to import pdf_service: {e}")
        return False
    
    try:
        from backend.main import app
        print("✓ main module imported successfully")
    except Exception as e:
        print(f"✗ Failed to import main module: {e}")
        return False
    
    return True

def main():
    """Main test function"""
    print("=== AI PDF Generator - Implementation Test ===\n")
    
    success = True
    success &= test_dependencies()
    success &= test_structure()
    success &= test_backend_imports()
    
    print("\n" + "="*50)
    if success:
        print("✓ All tests passed! Implementation appears to be complete.")
        return 0
    else:
        print("✗ Some tests failed. Please check the implementation.")
        return 1

if __name__ == "__main__":
    sys.exit(main())