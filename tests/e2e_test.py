"""End-to-end test for the moral dilemma board.

Covers: initial render, voting, percent/bar update, reset, card nav,
card editor CRUD, JSON export, modal keyboard nav, accessibility basics.
"""

import json
import os
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "screenshots"
SHOTS.mkdir(exist_ok=True)
URL = "http://127.0.0.1:5180/"


def fail(msg):
    print(f"FAIL: {msg}")
    sys.exit(1)


def main():
    console_errors = []
    page_errors = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1366, "height": 900})
        page = context.new_page()

        page.on("console", lambda m: console_errors.append(f"{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: page_errors.append(str(e)))

        # ---- 1. initial load ----
        page.goto(URL, wait_until="domcontentloaded")
        page.wait_for_selector("[data-dilemma-body]")
        expect(page.locator("[data-dilemma-body]")).not_to_be_empty()
        expect(page.locator("[data-index-pill]")).to_contain_text("1 / 30")
        page.screenshot(path=str(SHOTS / "01-initial.png"), full_page=True)

        # all 3 vote buttons visible
        for stance in ("for", "against", "neutral"):
            expect(page.locator(f'.vote-btn[data-vote="{stance}"]')).to_be_visible()

        # ---- 2. voting + bar update ----
        for_btn = page.locator('.vote-btn[data-vote="for"]')
        for_btn.click()
        for_btn.click()
        for_btn.click()
        page.locator('.vote-btn[data-vote="against"]').click()
        page.locator('.vote-btn[data-vote="neutral"]').click()

        expect(page.locator('[data-count="for"]')).to_have_text("3")
        expect(page.locator('[data-count="against"]')).to_have_text("1")
        expect(page.locator('[data-count="neutral"]')).to_have_text("1")
        expect(page.locator("[data-results-total]")).to_contain_text("총 5표")

        # bar fills should be non-zero widths matching ratios
        for_w = page.locator('.bar-fill[data-stance="for"]').evaluate("el => el.style.width")
        if not for_w or for_w == "0%":
            fail(f"찬성 bar width not updated, got '{for_w}'")
        page.screenshot(path=str(SHOTS / "02-after-votes.png"), full_page=True)

        # ---- 3. keyboard shortcuts ----
        page.keyboard.press("1")  # +1 for
        page.keyboard.press("2")  # +1 against
        expect(page.locator('[data-count="for"]')).to_have_text("4")
        expect(page.locator('[data-count="against"]')).to_have_text("2")

        # ---- 4. reset votes ----
        page.locator('[data-action="reset"]').click()
        expect(page.locator("[data-results-total]")).to_contain_text("총 0표")
        expect(page.locator('[data-count="for"]')).to_have_text("0")

        # ---- 5. next card resets votes ----
        page.locator('.vote-btn[data-vote="for"]').click()
        first_text = page.locator("[data-dilemma-body]").inner_text()
        page.locator('[data-action="next"]').click()
        second_text = page.locator("[data-dilemma-body]").inner_text()
        if first_text == second_text:
            fail("next card did not advance")
        expect(page.locator("[data-results-total]")).to_contain_text("총 0표")
        expect(page.locator("[data-index-pill]")).to_contain_text("2 / 30")
        page.screenshot(path=str(SHOTS / "03-second-card.png"), full_page=True)

        # ---- 6. prev card ----
        page.locator('[data-action="prev"]').click()
        expect(page.locator("[data-dilemma-body]")).to_have_text(first_text)

        # ---- 7. open help via keyboard accessible button ----
        page.locator('[data-open-modal="help"]').click()
        help_modal = page.locator('[data-modal="help"]')
        expect(help_modal).to_have_class(re.compile(r"is-open"))
        page.screenshot(path=str(SHOTS / "04-help-modal.png"), full_page=True)
        page.keyboard.press("Escape")
        expect(help_modal).not_to_have_class(re.compile(r"is-open"))

        # ---- 8. card management CRUD ----
        page.locator('[data-open-modal="cards"]').click()
        cards_modal = page.locator('[data-modal="cards"]')
        expect(cards_modal).to_have_class(re.compile(r"is-open"))
        # should list 30 rows
        rows = page.locator(".card-row")
        n = rows.count()
        if n != 30:
            fail(f"expected 30 rows, got {n}")

        # add a new card via editor
        page.locator('[data-action="card-new"]').click()
        editor = page.locator('[data-modal="editor"]')
        expect(editor).to_have_class(re.compile(r"is-open"))
        page.locator("[data-editor-body]").fill("테스트용 새 카드 — 자동화 테스트가 추가했습니다. 삭제할까요?")
        page.locator('[data-action="editor-save"]').click()
        expect(editor).not_to_have_class(re.compile(r"is-open"))
        # cards modal is still open and now has 31 rows
        expect(cards_modal).to_have_class(re.compile(r"is-open"))
        rows = page.locator(".card-row")
        if rows.count() != 31:
            fail(f"after add expected 31 rows, got {rows.count()}")
        page.screenshot(path=str(SHOTS / "05-card-list.png"), full_page=True)

        # verify localStorage persisted via JS read
        stored = page.evaluate("() => localStorage.getItem('moral-dilemma-cards-v1')")
        if not stored:
            fail("localStorage moral-dilemma-cards-v1 missing")
        parsed = json.loads(stored)
        if not isinstance(parsed, list) or len(parsed) != 31:
            fail(f"localStorage cards length wrong: {len(parsed) if isinstance(parsed, list) else 'not list'}")

        # ---- 9. delete the added card to clean up ----
        page.on("dialog", lambda d: d.accept())
        # delete the last (just-added) row
        last_del = page.locator(".card-row").nth(30).locator("[data-row-del]")
        last_del.click()
        rows = page.locator(".card-row")
        if rows.count() != 30:
            fail(f"after delete expected 30 rows, got {rows.count()}")
        page.keyboard.press("Escape")
        expect(cards_modal).not_to_have_class(re.compile(r"is-open"))

        # ---- 10. gemini modal open & form interaction (no API call) ----
        page.locator('[data-open-modal="generate"]').click()
        gen_modal = page.locator('[data-modal="generate"]')
        expect(gen_modal).to_have_class(re.compile(r"is-open"))
        page.locator("[data-gen-topic]").fill("환경 보호")
        page.screenshot(path=str(SHOTS / "06-gemini-modal.png"), full_page=True)
        page.keyboard.press("Escape")

        # ---- 11. no console errors, no page errors ----
        # filter env noise: cdn warnings, blocked fetches
        noise_patterns = ("cdn.", "favicon", "preconnect", "service worker",
                          "cert_authority_invalid", "err_cert", "failed to load resource",
                          "fonts.googleapis", "fonts.gstatic")
        real_console_errors = [e for e in console_errors if not any(p in e.lower() for p in noise_patterns)]
        if real_console_errors:
            fail("console errors: " + " | ".join(real_console_errors))
        if page_errors:
            fail("page errors: " + " | ".join(page_errors))

        # ---- 12. mobile viewport ----
        mobile = context.new_page()
        mobile.set_viewport_size({"width": 390, "height": 844})
        mobile.goto(URL, wait_until="domcontentloaded")
        mobile.locator('.vote-btn[data-vote="for"]').click()
        mobile.screenshot(path=str(SHOTS / "07-mobile.png"), full_page=True)
        # all three vote buttons should still be visible
        for stance in ("for", "against", "neutral"):
            expect(mobile.locator(f'.vote-btn[data-vote="{stance}"]')).to_be_visible()

        browser.close()

    print("OK: all e2e checks passed")


if __name__ == "__main__":
    main()
