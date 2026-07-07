# Pinterest Image Scraper

A Python script to scrape and download images from Pinterest using Selenium. This script bypasses manual saving by auto-scrolling, extracting image links, and downloading them straight to your local directory. Supports both **Microsoft Edge** and **Google Chrome**.

## Features
- **Multi-Browser Support**: Choose between Microsoft Edge and Google Chrome directly from the terminal.
- **Organized Storage**: Automatically creates dedicated folders for each search keyword inside an `images/` directory.

## Prerequisites

Before running the script, ensure you have the following installed:
- Python 3.7 or higher
- Microsoft Edge or Google Chrome Browser
- Required Python libraries

Install the required dependencies using pip. It is highly recommended to use a virtual environment (`venv`) to keep dependencies isolated:

```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment (Windows)
venv\Scripts\activate

# Activate the virtual environment (Mac/Linux)
source venv/bin/activate

# Install required dependencies
pip install requests selenium webdriver-manager
```

## How It Works

1. **Browser Selection**: When you run the script, it will prompt you to select your preferred browser (Edge or Chrome).
2. **Initialization**: The script launches your chosen browser in the background, utilizing your default user profile.
3. **Search & Load**: It navigates to the Pinterest search page for your requested keyword and waits 15 seconds to allow the page to fully load and resolve any manual login prompts if necessary.
4. **Scraping URLs**: It scrolls down the page automatically, capturing the source URLs of all images and converting them to their highest available resolution (e.g., replacing `/236x/` with `/originals/`).
5. **Downloading**: Once the target number of URLs is collected (or the scroll limit is reached), the script downloads the images into a neatly organized folder: `images/{keyword}/`.

## How to Use

1. **Close Your Browser**: Ensure that **all windows** of your chosen browser (Edge or Chrome) are completely closed. The script needs exclusive access to your browser's user profile data to run correctly.
2. Open your terminal or command prompt in the project directory.
3. Run the script:
   ```bash
   python app.py
   ```
4. Enter `1` for Microsoft Edge or `2` for Google Chrome when prompted.
5. Enter the search keyword (e.g., `Cyberpunk Cityscape`).
6. Enter the desired number of images you want to download.
7. Sit back and wait while the script downloads the images to your computer.

## Browser Setup & Notes

This script is configured to use your regular browser profile on a Windows environment. It automatically locates your user data directory based on your choice:
- **Edge**: `C:\Users\{Your_Username}\AppData\Local\Microsoft\Edge\User Data`
- **Chrome**: `C:\Users\{Your_Username}\AppData\Local\Google\Chrome\User Data`

**Why use your default profile?** 
By inheriting your regular browser session, the script acts as "you". If you are already logged into Pinterest on your browser, the script will also be logged in. This effectively bypasses the aggressive login pop-ups that Pinterest often shows to guest users.

**Note on initial setup**: The script uses `webdriver-manager`, so it will automatically download the correct version of `msedgedriver.exe` or `chromedriver.exe` for you. You do not need to download drivers manually.

## Troubleshooting

### 1. `[!] ERROR: Please ensure all [Browser] instances are CLOSED...`
**Cause**: You have an instance of your chosen browser running in the background. Selenium cannot use your user profile if the browser is currently open.
**Fix**: Close all windows of that browser. If the error persists, open Task Manager (`Ctrl + Shift + Esc`), find any hidden processes (like `msedge.exe` or `chrome.exe`), and forcefully end them.

### 2. The script only downloads a few images and stops.
**Cause**: Pinterest might have locked the page with a login pop-up, or your internet connection caused the page to load too slowly.
**Fix**: 
- Open your browser manually, navigate to Pinterest, log into your account, and check the "Remember Me" option. Close the browser, and run the script again.
- If the issue persists, the script includes a 15-second initial wait time that you can manually extend in `app.py` if your internet is slow.

### 3. Images are downloaded in medium resolution instead of high resolution.
**Cause**: Some images on Pinterest do not have a public `/originals/` resolution available on their servers.
**Fix**: This is normal. The script is programmed to automatically fall back to the highest available medium resolution (usually `736x`) to ensure you still get the image instead of failing entirely.

### 4. Permission Denied / File Path Errors
**Cause**: The script doesn't have permission to write to the current directory, or the keyword contains illegal characters.
**Fix**: Run the terminal as Administrator. The script automatically replaces spaces with underscores, but try to avoid using special characters in your search keywords.

## Disclaimer

Web scraping may violate Pinterest's Terms of Service. Use responsibly, respect copyright laws, and avoid sending an excessive number of automated requests in a short period of time.
