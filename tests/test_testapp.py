import allure
import pytest
from appium.webdriver.common.appiumby import AppiumBy

@allure.title("Verificar que la app Contacts abre correctamente")
@allure.description("Verifica que la app Contacts abre en el simulador iOS")
def test_app_opens(driver):
    with allure.step("Verificar que la app está abierta"):
        assert driver.page_source is not None

@allure.title("Verificar elementos de la app Contacts")
@allure.description("Verifica que los elementos principales están visibles")
def test_elements_visible(driver):
    with allure.step("Buscar elementos en pantalla"):
        elements = driver.find_elements(AppiumBy.CLASS_NAME, "XCUIElementTypeButton")
        assert len(elements) > 0

@allure.title("Verificar barra de navegación")
@allure.description("Verifica que la app tiene elementos de navegación")
def test_navigation_bar(driver):
    with allure.step("Buscar barra de navegación"):
        nav_bars = driver.find_elements(AppiumBy.CLASS_NAME, "XCUIElementTypeNavigationBar")
        assert len(nav_bars) > 0