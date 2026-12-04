# SauceDemo - Page Object 

## Структура

- `pages/` - Page Object для страниц приложения
- `models/` - Value Objects и тестовые данные
- `steps/` - бизнес-сценарии
- `tests/` - UI-тесты
- `config/` - настройки запуска
- `conftest.py` - WebDriver fixture и скриншоты при падениях


## Запуск

Все тесты | без формирования allure отчета:

```bash
pytest
```

Только smoke | без формирования allure отчета:

```bash
pytest -m smoke
```

Все тесты | с формированием allure отчета:

```bash
pytest --alluredir=allure-results
```
Запуск просмотра allure отчета:
```bash
allure serve allure-results
```
 

