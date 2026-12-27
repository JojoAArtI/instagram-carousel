"""Check a carousel deck and export every slide as a 1080x1350 PNG, plus overview.png.

Usage: python render.py path/to/deck.html
Writes to a folder named after the deck, next to it. Needs Chrome, Chromium or Edge, and nothing else.
Set CHROME to the browser's path if it is not found.
"""
import html, json, os, pathlib, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

PLACES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def find_browser():
    names = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"]
    found = os.environ.get("CHROME") or next(filter(None, map(shutil.which, names)), None)
    found = found or next((p for p in PLACES if os.path.exists(p)), None)
    return found or sys.exit("No Chrome, Chromium or Edge found. Install one, or set CHROME to its path.")


def run(browser, url, size, *extra):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        args = [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                "--force-device-scale-factor=1", "--no-first-run", "--virtual-time-budget=8000",
                f"--user-data-dir={profile}", f"--window-size={size[0]},{size[1]}"]
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            args.append("--no-sandbox")  # Chrome refuses to start as root in a container without this
        return subprocess.run([*args, *extra, url], check=True, capture_output=True, timeout=120).stdout.decode("utf8")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    deck = pathlib.Path(sys.argv[1]).resolve()
    if not deck.is_file():
        sys.exit(f"No such file: {deck}")
    browser, url, out = find_browser(), deck.as_uri(), deck.with_suffix("")

    report = re.search(r'<html[^>]* data-report="([^"]*)"', run(browser, url, (1080, 1350), "--dump-dom"))
    if not report:
        sys.exit("The deck did not finish loading. Is carousel.js next to it, and linked at the end?")
    report = json.loads(html.unescape(report[1]))
    count = report["slides"]
    if not count:
        sys.exit('No slides found. Each one is a <section class="slide">.')

    out.mkdir(exist_ok=True)
    for old in out.glob("*.png"):  # a shorter deck must not leave slides from the last export behind
        if old.stem.isdigit() and int(old.stem) > count:
            old.unlink()
    rows = -(-count // 4)
    jobs = [(f"{url}?slide={n}", (1080, 1350), out / f"{n}.png") for n in range(1, count + 1)]
    jobs.append((f"{url}?sheet", (1757, round((rows * 1374 - 24) * 0.4)), out / "overview.png"))
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda job: run(browser, job[0], job[1], f"--screenshot={job[2]}"), jobs))
    missing = [job[2].name for job in jobs if not job[2].exists()]

    print(f"{count} slides in {out}")
    for problem in report["problems"] + [f"not written: {name}" for name in missing]:
        print("PROBLEM", problem)
    sys.exit(bool(report["problems"] or missing))


if __name__ == "__main__":
    main()
