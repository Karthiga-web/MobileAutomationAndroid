import yaml
from pathlib import Path


def load_config():
    config_path = Path(__file__).resolve().parent / "config.yaml"
    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def get_android_caps():
    cfg = load_config()
    android = cfg["android"]

    caps = {
        "platformName": android["platformName"],
        "appium:automationName": android["automationName"],
        "appium:deviceName": android["deviceName"],
        "appium:udid": android["udid"],
        "appium:app": str(Path(android["app"]).resolve()),
        "appium:newCommandTimeout": android["newCommandTimeout"],
        "appium:autoGrantPermissions": True,
        "appium:noReset": False
    }

    if "appPackage" in android and android["appPackage"]:
        caps["appium:appPackage"] = android["appPackage"]

    if "appActivity" in android and android["appActivity"]:
        caps["appium:appActivity"] = android["appActivity"]

    return caps


def get_server_url():
    cfg = load_config()
    return cfg["appium"]["server_url"]