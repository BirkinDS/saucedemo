import os

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")
BROWSER = os.getenv("BROWSER", "chrome").lower()
HEADLESS = os.getenv("HEADLESS", "false").lower() in {"1", "true", "yes"}
DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "10"))
