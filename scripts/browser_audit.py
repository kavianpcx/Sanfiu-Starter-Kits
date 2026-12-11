"""Audit the live, seeded Django kits with Playwright and optional WebP home captures."""
import argparse
import io
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
from urllib.request import urlopen

from PIL import Image
from playwright.sync_api import sync_playwright
from smoke_downloads import DETAILS, LOGIN

ROOT = Path(__file__).resolve().parents[1]
SECONDARY = {
    "market": ["/?q=no-results-example", "/cart/", "/accounts/login/"],
    "marketplace": ["/?q=no-results-example", "/cart/"],
    "live": ["/?q=no-results-example"],
    "tickets": ["/?q=no-results-example", "/accounts/buyer-login/"],
    "academy": ["/?q=no-results-example", "/accounts/signup/"],
    "devices": ["/?category=computers", "/?q=no-results-example"],
    "weather": ["/?q=no-results-example"],
    "world-clock": ["/?q=no-results-example"],
    "studio": ["/projects/", "/contact/"],
    "relay": ["/features/", "/contact/"],
    "fieldnotes": ["/stories/", "/stories/?q=no-results-example", "/contact/"],
}
WIDTHS = (320, 390, 768, 1440)
INSPECT = """() => ({
    width: document.documentElement.scrollWidth,
    viewport: document.documentElement.clientWidth,
    h1: document.querySelectorAll('main h1').length,
    hasReadableHeadline: (() => {
        const heading = document.querySelector('main h1');
        if (!heading) return false;
        const range = document.createRange();
        range.selectNodeContents(heading);
        return range.getBoundingClientRect().width > 5;
    })(),
    missing: [...document.images].filter(el=> el.complete && !el.naturalWidth).map(el=>el.getAttribute('src')),
    offenders: [...document.querySelectorAll('body *')].filter(el => {
        if (el.closest('.skip-link,[hidden]')) return false;
        const r = el.getBoundingClientRect(); return r.width && (r.right > innerWidth+1 || r.left < -1);
    }).slice(0,8).map(el=>[el.tagName, el.className.baseVal || el.className])
})"""


def audit(browser, name, kit, captures, require_skip):
    env = os.environ | {"DJANGO_DEBUG": "1", "DJANGO_ALLOWED_HOSTS": "127.0.0.1", "DB_ENGINE": "sqlite"}
    for args in (["migrate", "--noinput", "--verbosity", "0"], ["seed_demo"], ["check"], ["makemigrations", "--check", "--dry-run"]):
        subprocess.run([sys.executable, "manage.py", *args], cwd=kit, env=env, check=True, stdout=subprocess.DEVNULL)
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    origin = f"http://127.0.0.1:{port}"
    problems = []
    with subprocess.Popen([sys.executable, "manage.py", "runserver", f"127.0.0.1:{port}", "--noreload"],
                          cwd=kit, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) as server:
        try:
            for _ in range(60):
                try:
                    with urlopen(origin, timeout=1):
                        break
                except OSError:
                    time.sleep(.15)
            else:
                raise RuntimeError(f"{name} server did not start")
            for width in WIDTHS:
                context = browser.new_context(viewport={"width": width, "height": 900}, reduced_motion="reduce")
                # Audit only bundled assets, not external services.
                context.route("**/*", lambda route: route.continue_() if route.request.url.startswith(origin + "/") else route.abort())
                page = context.new_page()
                page_errors = []
                page.on("pageerror", lambda error: page_errors.append(str(error)))
                paths = dict.fromkeys(["/", DETAILS[name], LOGIN.get(name, "/account/settings/sign-in/"), *SECONDARY.get(name, [])])
                for path in paths:
                    page_errors.clear()
                    response = page.goto(origin + path, wait_until="load")
                    page.evaluate("document.fonts.ready.then(() => true)")
                    report = page.evaluate(INSPECT)
                    if response.status != 200 or report["width"] > width + 1 or report["h1"] != 1 or not report["hasReadableHeadline"] or report["missing"] or page_errors:
                        problems.append([width, path, response.status, report, list(page_errors)])
                    if require_skip and path == "/":
                        page.keyboard.press("Tab")
                        if page.evaluate("document.activeElement.getAttribute('href')") != "#main-content":
                            problems.append([width, path, "skip link isn't the first keyboard target"])
                        page.keyboard.press("Enter")
                        if page.evaluate("document.activeElement.id") != "main-content":
                            problems.append([width, path, "skip link did not move focus into main"])
                        page.evaluate("scrollTo(0,0)")
                        page.evaluate("document.activeElement.blur()")
                    if path == "/" and name == "world-clock":
                        page.locator("#from-zone").select_option("America/New_York")
                        page.locator("#to-zone").select_option("Asia/Tokyo")
                        page.locator("#from-time").fill("2026-03-08T02:30")
                        page.locator("#converter-form button").click()
                        if "does not exist" not in page.locator("#converted-time").inner_text():
                            problems.append([width, path, "invalid daylight-saving time accepted"])
                        page.locator("#from-time").fill("2026-02-01T10:00")
                        page.locator("#converter-form button").click()
                        if "12:00 AM" not in page.locator("#converted-time").inner_text():
                            problems.append([width, path, "New York to Tokyo conversion did not match"])
                        page.reload()
                    if path == "/" and width == 390 and name in {"market", "academy", "live", "marketplace", "tickets", "weather", "devices", "world-clock"}:
                        search = page.get_by_role("search").first
                        field = search.locator("input[name=q]")
                        field.focus()
                        if field.evaluate("element => getComputedStyle(element).outlineStyle") == "none":
                            problems.append([width, path, "keyboard search field has no outline"])
                        field.fill("no-results-example")
                        with page.expect_navigation(wait_until="load") as navigation:
                            search.locator("button").click()
                        if "q=no-results-example" not in page.url or navigation.value.status != 200:
                            problems.append([width, path, "mobile search did not return results page"])
                        page.goto(origin + path, wait_until="load")

                    if path == "/" and width in (390, 1440) and captures:
                        directory = kit if captures == "source" else Path(captures)
                        directory.mkdir(exist_ok=True, parents=True)
                        image = Image.open(io.BytesIO(page.screenshot(animations="disabled"))).convert("RGB")
                        filename = "preview-mobile.webp" if width == 390 else "preview.webp"
                        image.save(directory / (filename if captures == "source" else f"{name}-{filename}"), "WEBP", quality=86)
                context.close()
        finally:
            server.terminate()
    print(f"{name}: {len(paths) * len(WIDTHS)} viewport/page checks, {len(problems)} issues", flush=True)
    for problem in problems:
        print(json.dumps(problem), flush=True)
    return len(problems)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kits", choices=DETAILS, nargs="+")
    parser.add_argument("--captures", help="Output directory, or 'source' to regenerate repository WebP files")
    parser.add_argument("--require-skip", action="store_true")
    parser.add_argument("--chromium", help="Path to installed Chromium; omit for Playwright's browser")
    args = parser.parse_args()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.chromium, args=["--no-sandbox", "--disable-gpu"])
        errors = sum(audit(browser, name, next((ROOT / "templates").glob(f"*/sanfiu-{name}")), args.captures, args.require_skip) for name in args.kits)
        browser.close()
    sys.exit(bool(errors))
