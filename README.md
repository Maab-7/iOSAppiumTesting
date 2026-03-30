# iOS Appium Testing

Proyecto de automatización de pruebas Mobile para iOS utilizando Appium y Python.

## 🛠️ Tecnologías

- Python 3.11
- Appium 3.x
- Appium Python Client
- XCUITest
- Pytest
- Allure Reports
- Jenkins (CI/CD)
- Xcode (Simulador iPhone 17 Pro - iOS 26.4)

## 📁 Estructura del proyecto

```
iOSAppiumTesting/
├── tests/
│   └── test_testapp.py
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## ✅ Casos de prueba

| Test                    | Descripción                                           |
| ----------------------- | ----------------------------------------------------- |
| `test_app_opens`        | Verifica que la app Contacts abre correctamente       |
| `test_elements_visible` | Verifica que los elementos principales están visibles |
| `test_navigation_bar`   | Verifica que la barra de navegación está presente     |

## 🚀 Prerequisitos

- Xcode instalado con simulador iOS
- Simulador iPhone 17 Pro corriendo
- Appium 3.x instalado y corriendo
- Node.js 20 instalado via nvm

## 🔧 Instalación y ejecución

### 1. Iniciar simulador

Abrir Xcode → Open Developer Tool → Simulator → iPhone 17 Pro

### 2. Iniciar Appium

```bash
appium
```

### 3. Clonar el repositorio

```bash
git clone https://github.com/Maab-7/iOSAppiumTesting.git
cd iOSAppiumTesting
```

### 4. Crear entorno virtual

```bash
python3.11 -m venv venv
source venv/bin/activate
```

### 5. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 6. Ejecutar tests

```bash
pytest tests/test_testapp.py -v
```

### 7. Ver reporte Allure

```bash
allure serve allure-results
```

## 📊 Allure Reports

El proyecto genera reportes detallados con Allure mostrando cada paso de los tests con duración y estado.

## 🔄 CI/CD

El proyecto está integrado con Jenkins para ejecución automática con generación de reportes Allure.
