#!/usr/bin/env python3
"""End-to-end smoke test for the offline campus demo."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
LEGACY = Path(os.getenv("LEGACY_PROTOTYPE_URL", ROOT / "legacy/procedural-prototype/index.html"))
URL = LEGACY.resolve().as_uri()
ARTIFACTS = Path(os.getenv("TEST_ARTIFACT_DIR", ROOT / "test-results"))
ARTIFACTS.mkdir(parents=True, exist_ok=True)


def launch(p):
    executable = os.getenv("PLAYWRIGHT_CHROMIUM_EXECUTABLE")
    kwargs = {
        "headless": True,
        "args": [
            "--use-angle=swiftshader",
            "--enable-unsafe-swiftshader",
            "--ignore-gpu-blocklist",
            "--enable-webgl",
        ],
    }
    if executable:
        kwargs["executable_path"] = executable
    return p.chromium.launch(**kwargs)


def assert_no_errors(errors):
    assert not errors, "Browser errors:\n" + "\n".join(errors)


def desktop_flow(browser):
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    errors = []
    page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
    page.on("console", lambda m: errors.append(f"console: {m.text}") if m.type == "error" else None)
    page.goto(URL, wait_until="load")
    page.locator("#loading.done").wait_for(state="attached", timeout=5000)
    assert page.locator("#loading").evaluate("e => getComputedStyle(e).display") == "none"
    assert page.locator(".building-card").count() == 10
    assert page.locator(".map-label").count() == 10
    assert page.locator("#gl").evaluate("e => e.width > 1000 && e.height > 600")
    metrics = page.evaluate("window.__campusMetrics()")
    assert metrics["buildingModules"] == 10
    assert metrics["facilityModules"] >= 9
    assert metrics["campusDrawRecords"] <= 2500, metrics
    signatures = metrics["moduleSignatures"]
    assert len({module["builder"] for module in signatures.values()}) == 10
    assert len({module["layout"] for module in signatures.values()}) == 10
    assert all(module["drawRecords"] > 0 for module in signatures.values())

    page.locator("#langBtn").click()
    assert page.locator("#brandTitle").inner_text() == "Chenguang University · 3D Campus"
    assert "Administration Building" in page.locator(".building-card").first.inner_text()
    page.locator("#voiceBtn").click()
    assert page.locator("#voicePanel").evaluate("e => e.classList.contains('open')")
    assert page.locator("#voicePlay").inner_text() == "Play"
    page.locator("#voiceNext").click()
    page.locator("#voiceStop").click()
    page.locator("#voiceClose").click()
    page.locator("#langBtn").click()

    page.locator("#searchInput").fill("創客")
    assert page.locator(".building-card").count() == 1
    page.locator("#clearSearch").click()

    page.locator('.building-card[data-id="engineering"]').click()
    assert page.locator("#detailName").inner_text() == "工程實驗大樓"
    page.locator("#routeToBtn").click()
    assert page.locator("#routeResult").evaluate("e => e.classList.contains('show')")
    assert "m" in page.locator("#routeDistance").inner_text()

    page.locator("#enterBuildingBtn").click()
    assert "interior" in (page.locator("body").get_attribute("class") or "")
    assert page.locator(".floor-tab").count() == 5
    assert page.locator(".room-card").count() >= 7
    page.locator('.floor-tab[data-floor="2"]').click()
    assert page.locator('.floor-tab[data-floor="2"]').evaluate("e => e.classList.contains('active')")
    page.locator(".room-card").first.click()
    assert page.locator("#roomInfo").evaluate("e => e.classList.contains('open')")
    page.locator("#walkBtn").click()
    assert page.locator("#walkBtn").evaluate("e => e.classList.contains('active')")
    page.locator("#backCampus").click()
    assert "interior" not in (page.locator("body").get_attribute("class") or "")
    assert page.locator("#detail").evaluate("e => e.classList.contains('open')")

    expected_floors = {
        "admin": 5,
        "library": 4,
        "teaching": 5,
        "gym": 2,
        "business": 6,
        "engineering": 5,
        "student": 3,
        "arts": 4,
        "health": 2,
        "dorm": 6,
    }
    for building_id, floors in expected_floors.items():
        page.locator(f'.building-card[data-id="{building_id}"]').click()
        page.locator("#enterBuildingBtn").click()
        assert page.locator(".floor-tab").count() == floors, building_id
        assert page.locator(".room-card").count() >= 7, building_id
        metrics = page.evaluate("window.__campusMetrics()")
        assert metrics["currentBuilding"] == building_id
        assert metrics["activeInteriorDrawRecords"] <= 1500, metrics
        page.locator("#backCampus").click()

    page.screenshot(path=str(ARTIFACTS / "desktop-campus.png"))
    assert_no_errors(errors)
    page.close()


def mobile_flow(browser):
    page = browser.new_page(viewport={"width": 390, "height": 844})
    errors = []
    page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
    page.on("console", lambda m: errors.append(f"console: {m.text}") if m.type == "error" else None)
    page.goto(URL, wait_until="load")
    page.locator("#loading.done").wait_for(state="attached", timeout=5000)
    page.locator("#mobileListToggle").click()
    assert page.locator("#sidebar").evaluate("e => e.classList.contains('mobile-open')")
    page.locator('.building-card[data-id="library"]').click()
    assert not page.locator("#sidebar").evaluate("e => e.classList.contains('mobile-open')")
    page.locator("#enterBuildingBtn").click()
    assert page.locator("#interiorHud").evaluate("e => e.classList.contains('open')")
    page.locator("#backCampus").click()
    assert page.locator("#gl").evaluate("e => e.width >= 390 && e.height >= 800")
    assert_no_errors(errors)
    page.close()


def main():
    with sync_playwright() as p:
        browser = launch(p)
        try:
            desktop_flow(browser)
            mobile_flow(browser)
        finally:
            browser.close()
    print("Smoke tests passed: desktop and mobile campus/interior flows.")


if __name__ == "__main__":
    main()
