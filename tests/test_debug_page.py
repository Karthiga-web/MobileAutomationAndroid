from pathlib import Path


def test_debug_page_source(driver):
    Path("reports").mkdir(exist_ok=True)

    driver.save_screenshot("reports/debug_home.png")

    with open("reports/page_source.xml", "w", encoding="utf-8") as file:
        file.write(driver.page_source)

    assert True