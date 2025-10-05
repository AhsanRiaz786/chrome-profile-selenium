# Chrome Profile Selenium Automation for macOS

This script allows you to run Selenium automation using your existing Chrome profile on macOS, preserving all your login sessions, cookies, and browser data.

## 🚀 Quick Start

### Prerequisites
- macOS (tested on macOS 10.14+)
- Python 3.7 or higher
- Google Chrome browser installed

### Easy Installation & Setup

1. **Download/Clone this project** to your Mac
2. **Open Terminal** and navigate to the project folder:
   ```bash
   cd /path/to/selenium-with-chrome-profile
   ```
3. **Run the setup script**:
   ```bash
   ./setup.sh
   ```
4. **Run the automation**:
   ```bash
   ./run.sh
   ```

That's it! 🎉

## 📋 What This Script Does

- ✅ Uses your existing Chrome profile (keeps you logged in everywhere)
- ✅ Preserves all cookies, sessions, and saved passwords
- ✅ Tests Google, YouTube, and Instagram to verify sessions work
- ✅ Automatically handles Chrome driver installation
- ✅ Provides debugging information for troubleshooting
- ✅ Keeps browser open for manual testing after automation

## 🔧 Manual Installation (if setup.sh fails)

1. **Install Python dependencies**:
   ```bash
   pip3 install selenium webdriver-manager
   ```

2. **Make sure Chrome is completely closed**:
   ```bash
   pkill -9 "Google Chrome"
   ```

3. **Run the script**:
   ```bash
   python3 main.py
   ```

## 📖 How It Works

### Profile Management
The script creates a temporary copy of your Chrome profile to avoid conflicts:
- Original profile: `~/Library/Application Support/Google/Chrome/`
- Temporary copy: Created in system temp directory
- Preserves: Cookies, login data, preferences, and session information

### Safety Features
- **Process Management**: Automatically closes Chrome before starting
- **Profile Copying**: Uses temporary copies to prevent data corruption  
- **Error Handling**: Comprehensive error messages and troubleshooting tips
- **Session Verification**: Tests login status on major websites

## 🛠 Customization

### Using Different Chrome Profiles
If you have multiple Chrome profiles, you can specify which one to use:

```python
# In main.py, line 168:
driver = setup_chrome_with_profile(profile_name="Profile 1", use_temp_copy=True)
```

Common profile names:
- `"Default"` - Your main profile
- `"Profile 1"` - Second profile  
- `"Person 1"` - Named profiles

### Adding Your Own Automation
Add your automation code in the `main()` function after line 207:

```python
# Your automation code here
driver.get("https://your-website.com")
element = driver.find_element(By.ID, "your-element")
element.click()
```

## 🔍 Troubleshooting

### Common Issues & Solutions

**❌ "Chrome is already running" error**
```bash
# Solution: Close Chrome completely
pkill -9 "Google Chrome"
```

**❌ "chromedriver not found" error**
```bash
# Solution: Update webdriver-manager
pip3 install --upgrade webdriver-manager
```

**❌ "Profile directory not found" error**
- Check if Chrome is installed in Applications folder
- Try running Chrome manually first to create default profile

**❌ Pages not loading properly**
- Increase wait times in the script
- Check your internet connection
- Try setting `use_temp_copy=False` in line 168

### Debug Mode
For more detailed debugging, the script already includes:
- URL verification after each page load
- Element detection for login status
- Comprehensive error messages

## 📁 Project Structure

```
selenium-with-chrome-profile/
├── main.py           # Main automation script
├── requirements.txt  # Python dependencies
├── setup.sh         # Automated setup script
├── run.sh           # Quick run script
├── README.md        # This file
└── selenium_env/    # Virtual environment (created by setup.sh)
```

## 🔒 Privacy & Security

- **Local Only**: All profile data stays on your Mac
- **Temporary Copies**: Original profile is never modified
- **No Data Collection**: Script doesn't send any data anywhere
- **Session Safety**: Uses read-only copies of your browser data

## 💡 Advanced Usage

### Custom Chrome Options
Modify the `setup_chrome_with_profile()` function to add more Chrome options:

```python
options.add_argument("--window-size=1920,1080")  # Set window size
options.add_argument("--incognito")              # Use incognito mode
options.add_argument("--headless")               # Run without GUI
```

### Selenium Best Practices
- Always use `WebDriverWait` for dynamic content
- Use explicit waits instead of `time.sleep()`
- Handle exceptions for robust automation

Example:
```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(driver, 10)
element = wait.until(EC.element_to_be_clickable((By.ID, "button-id")))
element.click()
```

## 🆘 Support

If you encounter issues:

1. **Check the console output** - the script provides detailed error messages
2. **Try the manual installation** steps above
3. **Verify Chrome version compatibility** - update Chrome if needed
4. **Check Python version**: `python3 --version` (should be 3.7+)

## 📝 License

This script is provided as-is for educational and automation purposes. Use responsibly and in accordance with website terms of service.

---

**Ready to automate? Run `./setup.sh` and then `./run.sh`!** 🚀
