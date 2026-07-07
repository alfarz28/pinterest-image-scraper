import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.chrome import ChromeDriverManager

def create_folder(folder_name):
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
    return folder_name

def get_high_res_url(image_url):
    if not image_url:
        return None
    if "pinimg.com" in image_url:
        parts = image_url.split('/')
        for i, part in enumerate(parts):
            if "x" in part and part.replace("x", "").isdigit():
                parts[i] = "originals"
                return "/".join(parts)
            elif part == "236x" or part == "474x" or part == "736x":
                parts[i] = "originals"
                return "/".join(parts)
        return image_url.replace("/236x/", "/originals/").replace("/474x/", "/originals/").replace("/736x/", "/originals/")
    return image_url

def scrape_pinterest_images(keyword, total_target, browser_choice):
    username_windows = os.getlogin()
    driver = None
    browser_name = ""

    try:
        if browser_choice == "1":
            browser_name = "Edge"
            options = webdriver.EdgeOptions()
            options.add_argument("--start-maximized")
            options.add_experimental_option('excludeSwitches', ['enable-logging']) 
            options.add_argument(f"--user-data-dir=C:\\Users\\{username_windows}\\AppData\\Local\\Microsoft\\Edge\\User Data")
            options.add_argument("--profile-directory=Default")
            driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()), options=options)
        elif browser_choice == "2":
            browser_name = "Chrome"
            options = webdriver.ChromeOptions()
            options.add_argument("--start-maximized")
            options.add_experimental_option('excludeSwitches', ['enable-logging']) 
            options.add_argument(f"--user-data-dir=C:\\Users\\{username_windows}\\AppData\\Local\\Google\\Chrome\\User Data")
            options.add_argument("--profile-directory=Default")
            driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
        else:
            print("[!] Invalid browser choice.")
            return

    except Exception as e:
        print(f"\n[!] ERROR: Please ensure all {browser_name} instances are CLOSED before running this script.")
        print(f"This script utilizes your existing {browser_name} session, which requires exclusive access.")
        return

    # 2. Navigate to Pinterest Search
    url = f"https://id.pinterest.com/search/pins/?q={keyword}"
    driver.get(url)
    
    print(f"\n[+] Initiating image search for '{keyword}' on Pinterest using {browser_name}...")
    print("[*] Allocating 15 seconds for initial page load and manual login bypass if required...")
    time.sleep(15) 
    
    save_folder = create_folder(os.path.join("images", keyword.replace(" ", "_")))
    collected_urls = set()
    scroll_attempts = 0
    max_scroll_attempts = 100 
    
    # 3. Scrolling and Image URL Extraction
    while len(collected_urls) < total_target and scroll_attempts < max_scroll_attempts:
        image_elements = driver.find_elements(By.TAG_NAME, "img")
        
        for img in image_elements:
            try:
                src = img.get_attribute("src")
                if src and "pinimg.com" in src:
                    src_hd = get_high_res_url(src)
                    if src_hd and src_hd not in collected_urls:
                        collected_urls.add(src_hd)
                        if len(collected_urls) >= total_target:
                            break
            except Exception:
                continue
        
        if len(collected_urls) >= total_target:
            break

        # Fallback scenario: Handle potential login pop-ups blocking the page
        try:
            driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
        except Exception:
            webdriver.ActionChains(driver).send_keys(Keys.ESCAPE).perform()
            time.sleep(1)
            driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)

        scroll_attempts += 1
        print(f"[*] Collecting image links... ({len(collected_urls)}/{total_target}) | Scroll attempt: {scroll_attempts}", end="\r")
        time.sleep(3) 

    print(f"\n[+] Collection complete! Successfully retrieved {len(collected_urls)} image links.")
    driver.quit()
    
    # 4. Downloading Images
    print("[+] Starting download process...")
    downloaded_count = 0
    for index, link in enumerate(collected_urls, 1):
        try:
            extension = link.split(".")[-1].split("?")[0]
            if len(extension) > 4 or "/" in extension: 
                extension = "jpg"
                
            file_path = os.path.join(save_folder, f"{keyword}_{index}.{extension}")
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
            response = requests.get(link, headers=headers, timeout=15)
            
            if response.status_code == 200:
                with open(file_path, 'wb') as f:
                    f.write(response.content)
                downloaded_count += 1
                print(f"[-] Downloaded {downloaded_count}/{len(collected_urls)}: {file_path}")
            else:
                alt_link = link.replace("/originals/", "/736x/")
                response_alt = requests.get(alt_link, headers=headers, timeout=15)
                if response_alt.status_code == 200:
                    with open(file_path, 'wb') as f:
                        f.write(response_alt.content)
                    downloaded_count += 1
                    print(f"[-] Downloaded (Medium Resolution) {downloaded_count}/{len(collected_urls)}: {file_path}")
                    
        except Exception as e:
            continue
            
    print(f"\n[🎉] Process finished! Successfully saved {downloaded_count} images to the '{save_folder}' directory.")

if __name__ == "__main__":
    print("=== PINTEREST IMAGE SCRAPER ===")
    print("Select your preferred browser:")
    print("1. Microsoft Edge")
    print("2. Google Chrome")
    browser_choice = input("Enter choice (1 or 2): ").strip()
    
    if browser_choice not in ["1", "2"]:
        print("Invalid choice. Please run the script again and select either 1 or 2.")
        exit()

    input_keyword = input("Enter search keyword: ")
    try:
        input_target = int(input("Enter the number of images to download: "))
        if input_target <= 0:
            print("The number of images must be greater than 0.")
        else:
            scrape_pinterest_images(input_keyword, input_target, browser_choice)
    except ValueError:
        print("Please enter a valid number.")