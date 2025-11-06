from selenium import webdriver
from selenium.webdriver.firefox.options import Options

def test_google_home():
    options = Options()
    options.add_argument("-headless")
    driver = webdriver.Firefox(options=options)  # selenium manager auto resolves driver
    driver.get("https://www.google.com/")
    assert "Google" in driver.title
    driver.quit()
