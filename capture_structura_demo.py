import json
import re
import time
from datetime import datetime
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "screenshots"
OUT.mkdir(exist_ok=True)

BASE_URL = "http://localhost:8502"
WORKSPACES = [
    "Command Center",
    "Structural Calculator",
    "Evidence Explorer",
    "Decision Register",
    "AI Benchmark Lab",
    "Report Studio",
]

manifest = {
    "project": "STRUCTURA-AI",
    "captured_at": datetime.now().astimezone().isoformat(),
    "base_url": BASE_URL,
    "screenshots": [],
}

def settle(page):
    page.wait_for_timeout(1800)
    page.locator("[data-testid='stApp']").wait_for(state="visible", timeout=15000)

def capture(page, workspace):
    filename = f"{len(manifest['screenshots']) + 1:02d}-{workspace.lower().replace(' ', '-')}.png"
    path = OUT / filename
    page.screenshot(path=str(path), full_page=True, animations="disabled")
    manifest["screenshots"].append({
        "workspace": workspace,
        "file": filename,
        "bytes": path.stat().st_size,
        "result": "CAPTURED",
    })
    print(f"PASS — {workspace}: {filename}")

def select_labeled_option(page, label_text, option_text):
    selector = page.locator("[data-testid='stSelectbox']").filter(
        has=page.get_by_text(label_text, exact=True)
    ).get_by_role("combobox")
    print(f"DEBUG — Selector label: {label_text}; matches: {selector.count()}")
    selector.click()
    page.wait_for_timeout(700)
    print("DEBUG — Visible dropdown options:", page.get_by_role("option").all_text_contents())
    option = page.get_by_role("option").filter(has_text=option_text).first
    option.wait_for(state="visible", timeout=10000)
    option.click()
    settle(page)

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(
        viewport={"width": 1600, "height": 1000},
        device_scale_factor=1,
    )
    page.set_default_timeout(12000)

    response = page.goto(BASE_URL, wait_until="domcontentloaded", timeout=30000)
    if response is None or response.status != 200:
        raise RuntimeError("Dashboard did not return HTTP 200.")
    settle(page)
    print("PASS — Dashboard opened at localhost:8502")

    # 1. Command Center — show the actual project status and summary.
    capture(page, "Command Center")

    # 2. Structural Calculator — use the existing sample calculation.
    page.get_by_role("radio", name="Structural Calculator").check(force=True)
    settle(page)
    values = ["200", "10000", "1.0", "20"]
    spinbuttons = page.get_by_role("spinbutton")
    for i, value in enumerate(values):
        spinbuttons.nth(i).fill(value)
    settle(page)
    capture(page, "Structural Calculator")

    # 3. Evidence Explorer — select actual Phase 3 convergence evidence.
    page.get_by_role("radio", name="Evidence Explorer").check(force=True)
    settle(page)
    select_labeled_option(page, "1. Select evidence phase", "Phase 3")
    select_labeled_option(
        page, "2. Select an evidence CSV", "L1_L2_L3_W_line_per_pier_convergence.csv"
    )

    # Search an actual pier identifier if it is present in the CSV.
    search_box = page.get_by_label("Search across all columns")
    search_box.fill("W07")
    settle(page)

    # Clear search so the complete dataset is visible in the screenshot.
    clear_button = page.get_by_role("button", name="Clear Search")
    if clear_button.count():
        clear_button.click()
        settle(page)

    # Configure a mesh-convergence plot using actual CSV columns.
    purpose_combo = page.locator("[data-testid='stSelectbox']").filter(
        has=page.get_by_text("3. Choose plot purpose", exact=True)
    ).get_by_role("combobox")
    purpose_combo.click()
    purpose_combo.press("ArrowDown")
    purpose_combo.press("ArrowDown")
    purpose_combo.press("ArrowDown")
    purpose_combo.press("Enter")
    settle(page)

    select_labeled_option(page, "X-axis column", "pier_id")
    select_labeled_option(page, "Y-axis column", "L1")
    select_labeled_option(page, "Chart type", "Line")
    select_labeled_option(page, "Optional grouping / series column", "None")

    page.get_by_role("button", name="Generate engineering plot").click()
    settle(page)
    capture(page, "Evidence Explorer")

    # 4. Decision Register — show all nine original decisions.
    page.get_by_role("radio", name="Decision Register").check(force=True)
    settle(page)
    all_button = page.get_by_role("button", name=re.compile(r"^All \("))
    all_button.click()
    settle(page)
    capture(page, "Decision Register")

    # 5. AI Benchmark Lab — show the real blank template and pending status.
    page.get_by_role("radio", name="AI Benchmark Lab").check(force=True)
    settle(page)
    capture(page, "AI Benchmark Lab")

    # 6. Report Studio — use a clearly labelled demonstration report title.
    page.get_by_role("radio", name="Report Studio").check(force=True)
    settle(page)
    page.get_by_label("Report title").fill(
        "STRUCTURA-AI — Automated Dashboard Demonstration"
    )
    page.get_by_role("textbox", name="Additional report notes").fill(
        "DEMONSTRATION REPORT. This preview uses the recorded research "
        "findings and current engineering decision statuses. "
        "The project remains preliminary, engineering validation is open, "
        "and the official PLE benchmark is pending. This is not an "
        "approved structural design or professional engineering approval."
    )
    settle(page)
    capture(page, "Report Studio")

    browser.close()

manifest["capture_count"] = len(manifest["screenshots"])
manifest["completed"] = manifest["capture_count"] == 6
manifest_path = OUT / "screenshot_manifest.json"
manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

print("\n=== AUTOMATED DEMO RESULT ===")
print(f"Captured: {manifest['capture_count']} of 6 workspaces")
print(f"Screenshot folder: {OUT}")
print(f"Manifest: {manifest_path}")
if not manifest["completed"]:
    raise RuntimeError("One or more workspace screenshots were not captured.")
print("PASS — All six workspace screenshots captured.")
