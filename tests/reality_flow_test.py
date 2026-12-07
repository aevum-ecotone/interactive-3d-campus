#!/usr/bin/env python3
"""Deterministic gameplay-flow test for the continuous-world systems prototype.

This validates movement, collision, door state, continuous coordinates, stairs,
guide interaction, NPC updates, and exit. It is not a photorealism test and does
not upgrade the development mannequin to an accepted production character.
"""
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


def simulate(page, codes, seconds):
    return page.evaluate(
        "([codes, seconds]) => window.__simulateGameInput(codes, seconds)",
        [codes, seconds],
    )


def assert_near(value, target, tolerance, label):
    assert abs(value - target) <= tolerance, f"{label}: {value} not near {target}"


def main():
    with sync_playwright() as p:
        browser = launch(p)
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        errors = []
        page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        page.on("console", lambda m: errors.append(f"console: {m.text}") if m.type == "error" else None)
        page.goto(URL, wait_until="load")
        page.locator("#loading.done").wait_for(state="attached", timeout=5000)
        page.locator("#gameBtn").click()
        page.locator("#beginGameBtn").click()

        start = page.evaluate("window.__campusMetrics()")
        assert start["gameMode"] is True
        assert start["playerGrounded"] is True
        assert start["movingNpcCount"] >= 4
        assert_near(start["playerPosition"][0], 0, .2, "gate x")
        assert_near(start["playerPosition"][2], -64, .2, "gate z")

        simulate(page, ["ShiftLeft", "KeyD"], 14.0)
        at_facade = simulate(page, ["ShiftLeft", "KeyW"], 5.0)
        assert at_facade["gameFloor"] == 1
        assert at_facade["doorOpen"] < .1
        blocked_z = at_facade["playerPosition"][2]
        blocked = simulate(page, ["ShiftLeft", "KeyW"], .5)
        assert blocked["playerPosition"][2] - blocked_z < .25, "closed door must block player"
        assert page.locator("#interactionPrompt").evaluate("e => e.classList.contains('show')")

        opened = page.evaluate("window.__interactGame()")
        assert opened["doorOpen"] > .8

        simulate(page, ["ShiftLeft", "KeyW"], 2.32)
        simulate(page, ["ShiftLeft", "KeyA"], 1.9)
        upper = simulate(page, ["ShiftLeft", "KeyW"], 1.8)
        assert upper["gameFloor"] == 2
        assert upper["playerPosition"][1] > 4.0
        assert upper["gameMode"] is True

        simulate(page, ["ShiftLeft", "KeyS"], .62)
        near_guide = simulate(page, ["ShiftLeft", "KeyD"], 1.9)
        assert near_guide["gameFloor"] == 2
        assert "show" in (page.locator("#interactionPrompt").get_attribute("class") or "")
        assert "導覽" in page.locator("#interactionPrompt").inner_text()
        page.evaluate("window.__interactGame()")
        assert page.locator("#voicePanel").evaluate("e => e.classList.contains('open')")
        page.screenshot(path=str(ARTIFACTS / "reality-level-two-guide.png"))

        simulate(page, ["ShiftLeft", "KeyA"], 1.9)
        lower = simulate(page, ["ShiftLeft", "KeyS"], 1.2)
        assert lower["gameFloor"] == 1
        simulate(page, ["ShiftLeft", "KeyW"], .22)
        simulate(page, ["ShiftLeft", "KeyD"], 1.9)
        outside = simulate(page, ["ShiftLeft", "KeyS"], 2.4)
        assert outside["playerPosition"][2] < -39.1
        assert outside["gameFloor"] == 0
        assert outside["playerGrounded"] is True

        assert not errors, "Browser errors:\n" + "\n".join(errors)
        browser.close()
    print("Reality flow passed: gate, collision, door, lobby, stairs, level-two guide, and exit.")


if __name__ == "__main__":
    main()
