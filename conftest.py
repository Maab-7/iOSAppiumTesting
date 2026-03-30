import pytest
from appium import webdriver
from appium.options.ios import XCUITestOptions

@pytest.fixture(scope="function")
def driver():
    options = XCUITestOptions()
    options.platform_name = "iOS"
    options.device_name = "iPhone 17 Pro"
    options.bundle_id = "com.apple.MobileAddressBook"
    options.automation_name = "XCUITest"
    options.no_reset = True

    driver = webdriver.Remote(
        command_executor="http://127.0.0.1:4723",
        options=options
    )

    yield driver
    driver.quit()