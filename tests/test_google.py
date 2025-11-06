from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from webdriver_manager.firefox import GeckoDriverManager

def test_google_home():
    options = Options()
    options.add_argument("-headless")
    driver = webdriver.Firefox(executable_path=GeckoDriverManager().install(), options=options)
    driver.get("https://www.google.com/")
    assert "Google" in driver.title
    driver.quit()
