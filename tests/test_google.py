import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from webdriver_manager.firefox import GeckoDriverManager

def test_google_home():
    opts = Options()
    opts.add_argument("-headless")
    driver = webdriver.Firefox(executable_path=GeckoDriverManager().install(), options=opts)
    try:
        driver.get("https://www.google.com/")
        assert "Google" in driver.title
    finally:
        driver.quit()