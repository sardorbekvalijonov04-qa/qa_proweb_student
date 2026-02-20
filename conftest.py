import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service


# Chrome
@pytest.fixture
def driver_chrome():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

# Edge
@pytest.fixture
def driver_edge():
    driver = webdriver.Edge()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


#Firefox
@pytest.fixture
def driver_firefox():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


