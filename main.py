#!/usr/bin/env python3
"""
Selenium script to use your existing Chrome profile on Mac
This script will open Chrome with your current profile, maintaining all sessions and cookies
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager  # Auto-downloads matching driver
import os
import time
import shutil
import subprocess
import tempfile
import sys
import platform

def check_system_requirements():
    """
    Check if the system meets requirements for running the script
    """
    print("🔍 Checking system requirements...")
    
    # Check OS
    if platform.system() != "Darwin":
        print("❌ This script is designed for macOS only.")
        print(f"   Current OS: {platform.system()}")
        return False
    
    print(f"✅ macOS detected: {platform.mac_ver()[0]}")
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 7):
        print(f"❌ Python 3.7+ required. Current: {python_version.major}.{python_version.minor}")
        print("   Please update Python: https://www.python.org/downloads/")
        return False
    
    print(f"✅ Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # Check if Chrome is installed
    chrome_path = "/Applications/Google Chrome.app"
    if not os.path.exists(chrome_path):
        print("❌ Google Chrome not found in Applications folder.")
        print("   Please install Chrome: https://www.google.com/chrome/")
        return False
    
    print("✅ Google Chrome found")
    
    # Check required Python packages
    try:
        import selenium
        print(f"✅ Selenium version: {selenium.__version__}")
    except ImportError:
        print("❌ Selenium not installed. Run: pip3 install selenium")
        return False
    
    try:
        import webdriver_manager
        print("✅ WebDriver Manager found")
    except ImportError:
        print("❌ WebDriver Manager not installed. Run: pip3 install webdriver-manager")
        return False
    
    print("✅ All requirements met!\n")
    return True

def get_chrome_profile_path():
    """
    Get the default Chrome profile path on Mac
    Returns the User Data directory path
    """
    home = os.path.expanduser("~")
    chrome_user_data = os.path.join(home, "Library", "Application Support", "Google", "Chrome")
    return chrome_user_data

def kill_chrome_processes():
    """
    Kill all Chrome processes to free up the profile
    """
    try:
        print("Closing any running Chrome instances...")
        subprocess.run(["pkill", "-9", "Google Chrome"], check=False)
        time.sleep(2)  # Wait for processes to fully terminate
        print("Chrome processes closed.")
    except Exception as e:
        print(f"Note: {e}")

def copy_profile_to_temp(original_profile_path, profile_name="Default"):
    """
    Copy profile to temp directory to avoid locks (preserves sessions)
    """
    temp_dir = tempfile.mkdtemp(prefix="ChromeTemp_")
    temp_profile = os.path.join(temp_dir, "UserData")  # Standard structure for temp
    
    source_profile = os.path.join(original_profile_path, profile_name)
    
    if os.path.exists(source_profile):
        print(f"Copying profile data (preserves logins; ~10-30s)...")
        shutil.copytree(source_profile, os.path.join(temp_profile, profile_name))
        
        # Copy critical session files
        critical_files = ["Local State", "First Run", "Preferences"]
        for file_name in critical_files:
            source_file = os.path.join(original_profile_path, file_name)
            if os.path.exists(source_file):
                shutil.copy2(source_file, temp_profile)
                print(f"  ✓ Copied {file_name}")
        
        # Copy cookies/login data
        web_data_files = ["Web Data", "Cookies", "Login Data"]
        for file_name in web_data_files:
            source_file = os.path.join(source_profile, file_name)
            dest_file = os.path.join(temp_profile, profile_name, file_name)
            if os.path.exists(source_file):
                try:
                    shutil.copy2(source_file, dest_file)
                    print(f"  ✓ Copied {file_name}")
                except:
                    pass
    
    return temp_profile

def setup_chrome_with_profile(profile_name="Default", use_temp_copy=True):  # Default to True for reliability
    """
    Setup Chrome driver with your existing profile
    """
    options = Options()
    
    if use_temp_copy:
        original_path = get_chrome_profile_path()
        user_data_dir = copy_profile_to_temp(original_path, profile_name)
        print(f"Using temporary profile copy at: {user_data_dir}")
    else:
        user_data_dir = get_chrome_profile_path()
        kill_chrome_processes()
    
    # Load profile
    options.add_argument(f"--user-data-dir={user_data_dir}")
    options.add_argument(f"--profile-directory={profile_name}")
    
    # Session preservation
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    # Keep open
    options.add_experimental_option("detach", True)
    options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
    options.add_experimental_option('useAutomationExtension', False)
    
    # Prefs for sessions
    prefs = {
        "credentials_enable_service": True,
        "profile.password_manager_enabled": True,
        "profile.default_content_setting_values.notifications": 1,
        "profile.managed_default_content_settings.images": 1
    }
    options.add_experimental_option("prefs", prefs)
    
    # Mac stability
    options.add_argument("--start-maximized")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")  # Fixes blank pages on Mac
    options.add_argument("--no-sandbox")
    options.add_argument("--remote-debugging-port=9222")
    
    # Service with auto-driver
    service = Service(ChromeDriverManager().install())
    
    # Implicit wait for loads
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(10)  # Global 10s wait for elements
    
    print("✅ Chrome launched with profile!")
    return driver

def safe_navigate_and_verify(driver, url, description="Page"):
    """
    Navigate and verify load with debugging
    """
    print(f"\nNavigating to {description}: {url}")
    driver.get(url)
    
    # Wait for basic load
    wait = WebDriverWait(driver, 15)  # Longer explicit wait
    try:
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        time.sleep(2)  # Extra buffer
    except Exception as e:
        print(f"⚠️ Load timeout: {e}")
    
    # Debug: Check URL and title
    current_url = driver.current_url
    title = driver.title
    print(f"  Current URL: {current_url}")
    print(f"  Page title: {title}")
    
    if url in current_url:
        print(f"✓ {description} loaded successfully!")
        return True
    else:
        print(f"❌ {description} failed to load (URL mismatch)")
        return False

def main():
    print("🚀 Chrome Profile Selenium Automation")
    print("=" * 50)
    
    # Check system requirements first
    if not check_system_requirements():
        print("\n❌ System requirements not met. Please fix the issues above and try again.")
        sys.exit(1)
    
    print("Starting Chrome with your existing profile...")
    print(f"Profile location: {get_chrome_profile_path()}")
    
    try:
        print("\n" + "="*70)
        print("Initializing Chrome...")
        print("="*70 + "\n")
        
        # Use temp copy (recommended for loading issues)
        driver = setup_chrome_with_profile(profile_name="Default", use_temp_copy=True)
        
    except Exception as e:
        print(f"\n{'='*70}")
        print("ERROR: Could not start Chrome")
        print(f"{'='*70}")
        print(f"Error: {e}\n")
        print("💡 Quick fixes:")
        print("1. pip3 install --upgrade selenium webdriver-manager")
        print("2. brew install chromedriver (if auto-download fails)")
        print("3. Make sure Chrome is completely closed: pkill -9 'Google Chrome'")
        print("4. Check Chrome installation: ls '/Applications/Google Chrome.app'")
        print(f"{'='*70}\n")
        sys.exit(1)
    
    try:
        # Test Google
        google_loaded = safe_navigate_and_verify(driver, "https://www.google.com", "Google")
        
        # Check login
        if google_loaded:
            try:
                wait = WebDriverWait(driver, 5)
                account_element = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[aria-label*='Google Account']")))
                print("✓ Google session active (account detected)!")
                try:
                    h1 = driver.find_element(By.TAG_NAME, "h1")
                    print(f"   Page heading: {h1.text}")
                except:
                    pass
            except:
                print("ℹ️ Google loaded, but check login manually.")
        
        # Test YouTube
        youtube_loaded = safe_navigate_and_verify(driver, "https://www.youtube.com", "YouTube")
        
        if youtube_loaded:
            try:
                avatar = driver.find_element(By.ID, "avatar-btn")
                print("✓ YouTube session active (avatar detected)!")
                try:
                    h1 = driver.find_element(By.TAG_NAME, "h1")
                    print(f"   Page heading: {h1.text}")
                except:
                    pass
            except:
                print("ℹ️ YouTube loaded, but check login manually.")

        instagram_loaded = safe_navigate_and_verify(driver, "https://www.instagram.com", "Instagram")
        if instagram_loaded:
            try:
                # Check for login indicators
                login_indicators = [
                    "[aria-label*='Profile']",
                    "[data-testid='user-avatar']", 
                    "svg[aria-label='Home']"
                ]
                logged_in = False
                for indicator in login_indicators:
                    try:
                        driver.find_element(By.CSS_SELECTOR, indicator)
                        logged_in = True
                        break
                    except:
                        continue
                
                if logged_in:
                    print("✓ Instagram session active!")
                else:
                    print("ℹ️ Instagram loaded, but check login manually.")
            except Exception as e:
                print(f"ℹ️ Instagram loaded, but couldn't verify login: {e}")
        
        print("\n" + "="*70)
        if google_loaded and youtube_loaded:
            print("🎉 SUCCESS: All pages loaded! Sessions preserved.")
            print("✅ Your existing Chrome profile is working with Selenium!")
        else:
            print("⚠️ PARTIAL SUCCESS: Some pages failed—see debug above.")
            print("💡 Try longer waits or set use_temp_copy=False in the script.")
        print("="*70)
        
        print("\n📚 Examples for automation:")
        print("- Search YouTube: driver.find_element(By.NAME, 'search_query').send_keys('query'); driver.find_element(By.ID, 'search-icon-legacy').click()")
        print("- Wait safely: WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'id')))")
        print("- Get current URL: current_url = driver.current_url")
        
        print("\n🔄 Browser stays open for testing. Close manually or press Ctrl+C to exit.")
        print("💡 Add your automation code after line 280 in main.py")
        
        # Keep script running
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n👋 Script interrupted by user.")
            
    except KeyboardInterrupt:
        print("\n👋 Script interrupted by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("💡 Try running the script again or check the troubleshooting section in README.md")
    finally:
        # driver.quit()  # Uncomment to auto-close browser
        print("🏁 Script ended. Browser remains open for testing.")

if __name__ == "__main__":
    main()