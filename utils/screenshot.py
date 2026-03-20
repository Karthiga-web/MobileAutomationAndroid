from pathlib import Path
from datetime import datetime


def take_screenshot(driver, test_name: str) -> str:
    Path("screenshots").mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = Path("screenshots") / f"{test_name}_{timestamp}.png"
    driver.save_screenshot(str(file_path))
    return str(file_path)