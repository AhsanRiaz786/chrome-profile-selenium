#!/usr/bin/env python3
"""
Test script to verify the Chrome Profile Selenium setup
This script performs basic checks without launching a full browser session
"""

import os
import sys
import platform
import subprocess

def test_system_compatibility():
    """Test if the system is compatible"""
    print("🧪 Testing System Compatibility")
    print("=" * 40)
    
    # Test OS
    if platform.system() != "Darwin":
        print(f"❌ macOS required, found: {platform.system()}")
        return False
    print(f"✅ macOS: {platform.mac_ver()[0]}")
    
    # Test Python
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print(f"❌ Python 3.7+ required, found: {version.major}.{version.minor}")
        return False
    print(f"✅ Python: {version.major}.{version.minor}.{version.micro}")
    
    # Test Chrome
    chrome_path = "/Applications/Google Chrome.app"
    if not os.path.exists(chrome_path):
        print("❌ Chrome not found in Applications")
        return False
    print("✅ Chrome: Found in Applications")
    
    # Test Chrome profile
    home = os.path.expanduser("~")
    profile_path = os.path.join(home, "Library", "Application Support", "Google", "Chrome")
    if not os.path.exists(profile_path):
        print("❌ Chrome profile directory not found")
        return False
    print("✅ Chrome Profile: Directory exists")
    
    return True

def test_dependencies():
    """Test Python dependencies"""
    print("\n🔍 Testing Dependencies")
    print("=" * 30)
    
    try:
        import selenium
        print(f"✅ Selenium: {selenium.__version__}")
    except ImportError:
        print("❌ Selenium: Not installed")
        return False
    
    try:
        import webdriver_manager
        print("✅ WebDriver Manager: Installed")
    except ImportError:
        print("❌ WebDriver Manager: Not installed")
        return False
    
    return True

def test_chrome_processes():
    """Test Chrome process management"""
    print("\n🔄 Testing Chrome Process Management")
    print("=" * 40)
    
    try:
        # Check if Chrome is running
        result = subprocess.run(["pgrep", "-x", "Google Chrome"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("⚠️  Chrome is currently running")
            print("   This is OK, but may cause profile locking issues")
        else:
            print("✅ Chrome is not running")
        return True
    except Exception as e:
        print(f"❌ Process check failed: {e}")
        return False

def main():
    print("🚀 Chrome Profile Selenium - Compatibility Test")
    print("=" * 55)
    
    all_tests_passed = True
    
    # Run tests
    if not test_system_compatibility():
        all_tests_passed = False
    
    if not test_dependencies():
        all_tests_passed = False
    
    if not test_chrome_processes():
        all_tests_passed = False
    
    # Final result
    print("\n" + "=" * 55)
    if all_tests_passed:
        print("🎉 ALL TESTS PASSED!")
        print("✅ Your system is ready to run the Chrome Profile Selenium script")
        print("\nNext steps:")
        print("1. Run: ./run.sh")
        print("2. Or run: python3 main.py")
    else:
        print("❌ SOME TESTS FAILED")
        print("Please fix the issues above before running the main script")
        print("\nFor help:")
        print("1. Check README.md")
        print("2. Run: ./setup.sh")
    print("=" * 55)
    
    return 0 if all_tests_passed else 1

if __name__ == "__main__":
    sys.exit(main())
