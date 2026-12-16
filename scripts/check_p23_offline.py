"""Optional Playwright regression test for the P23 standalone export."""
import csv
import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
URL = (ROOT / "data/exports/global-human.html").as_uri()
COUNTS = {"婚恋": 11, "生育": 0, "家庭观念": 34, "金钱观": 46,
          "心理需求": 52, "社交习惯": 41, "禁忌": 55}


def check_page(browser, width):
    page = browser.new_page(viewport={"width": width, "height": 860}, offline=True)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(URL)
    expect(page.locator("#overview")).to_contain_text("1351 / 1351")
    page.click("#overview")
    markets = page.locator("#gaps button")
    expect(markets).to_have_count(59)
    for topic, count in COUNTS.items():
        page.select_option("#gapTopic", topic)
        expect(markets).to_have_count(count)
    page.click("#cases")
    expect(page.locator("#results summary")).to_have_count(2)
    page.click("#overview")
    page.click("#newBatch")
    with page.expect_download() as download:
        page.click("#export")
    with download.value.path().open(encoding="utf-8-sig", newline="") as stream:
        data = list(csv.DictReader(stream))
    assert len(data) == 239 and all(row["source_urls"].startswith("https") for row in data)
    assert sum(not row["value"] for row in data) == 2
    page.click("#overview")
    markets.filter(has_text="FM").first.click()
    expect(page.locator("#market")).to_have_value("FM")
    expect(page.locator("#batch")).to_have_value("七主题合计")
    page.fill("#query", "FM-008")
    expect(page.locator("#results summary")).to_have_count(1)
    page.locator("#results summary").first.click()
    expect(page.locator("#results")).to_contain_text("Excerpt 6.22")
    assert page.evaluate("document.documentElement.scrollWidth") <= width
    assert not errors, errors
    page.close()
    print(f"{width}px 通过")


if __name__ == "__main__":
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        for width in (1366, 390):
            check_page(browser, width)
        browser.close()
