from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup

def test_chromium():
    """Example Selenium + BeautifulSoup test"""
    chrome_options = Options()
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.get('https://example.com')
    
    # Get page source for BeautifulSoup parsing
    soup = BeautifulSoup(driver.page_source, 'lxml')
    print(f"Page Title: {soup.title.string}")
    
    # Screenshot for AI vision testing
    driver.save_screenshot('example.png')
    print("Screenshot saved: example.png")
    
    driver.quit()

if __name__ == '__main__':
    test_chromium()
