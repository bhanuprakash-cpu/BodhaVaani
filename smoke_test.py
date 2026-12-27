"""Run against a local Streamlit instance with a disposable browser and no AI calls."""
import argparse
import os
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright


def check_study_room(browser, url, width):
    # This profile is disposable. Never touch a learner's saved lessons or deck.
    page = browser.new_page(viewport={"width": width, "height": 760})
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.set_default_timeout(15000)
    page.goto(url + "?lesson=cricket", wait_until="domcontentloaded")
    room = page.locator("#bv")

    def click(action):
        room.locator(f'[data-a="{action}"]:visible').click()

    expect(room.locator("#dialogTitle")).to_have_text("Question 1 of 3", timeout=60000)
    click("pick-0")
    expect(room.locator(".comparison .trace")).to_have_count(2)
    room.locator("#quizLang").select_option(label="Telugu · తెలుగు")
    expect(room.locator(".quizBox")).to_have_attribute("lang", "te")
    expect(room.locator(".comparison .trace")).to_have_count(2)
    room.locator("#quizLang").select_option(label="English")
    click("next")
    click("pick-0")
    click("next")
    click("pick-2")
    click("next")
    expect(room.locator(".scoreLine strong")).to_have_text("2 of 3 correct")
    click("queue")
    expect(room.locator(".review h3")).to_contain_text("range(6)")
    click("recall-1")
    expect(room.locator(".review")).to_contain_text("Next review")
    click("advanceCard")
    page.goto(url, wait_until="domcontentloaded")
    expect(room.locator(".cricket")).to_be_visible(timeout=60000)
    click("go-2" if width <= 850 else "review")
    expect(room.locator(".revCounts")).to_contain_text("1 Scheduled")
    click("go-3" if width <= 850 else "progress")
    expect(room.locator(".insights")).to_contain_text("2 correct answers out of 3.")
    assert not errors, errors
    page.close()
    print(f"Passed at {width}px - quiz, language switch, score and saved review")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("url", nargs="?", default="http://127.0.0.1:8501")
    args = parser.parse_args()
    if urlsplit(args.url).hostname not in {"localhost", "127.0.0.1", "::1"}:
        parser.error("Start BodhaVaani locally, then supply its local URL.")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        for width in (1280, 375):
            check_study_room(browser, args.url.rstrip("/") + "/", width)
        browser.close()
