#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["playwright==1.64.1"]
# ///
"""Run ./scripts/screenshots.py with Insight's frontend dependencies installed next door."""

import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
INSIGHT = ROOT.parent / "insight"
OUTPUT = ROOT / "static/screenshots"


def build(work):
    # SvelteKit and Vite write into both the project and node_modules. Only
    # link the installed packages, leaving caches and build output local.
    for folder in ("src", "static"):
        shutil.copytree(INSIGHT / folder, work / folder)
    for name in ("package.json", "tsconfig.json", "vite.config.js"):
        shutil.copy(INSIGHT / name, work)
    modules = work / "node_modules"
    modules.mkdir()
    for package in (INSIGHT / "node_modules").glob("*"):
        if not package.name.startswith("."):
            (modules / package.name).symlink_to(package)

    # Install Tauri's own mock before SvelteKit registers event listeners.
    hooks = work / "src/hooks.client.ts"
    hooks.write_text(
        "import { mockIPC } from '@tauri-apps/api/mocks';\n"
        "mockIPC(window.insight, { shouldMockEvents: true });\n" + hooks.read_text()
    )
    subprocess.run(
        [INSIGHT / "node_modules/.bin/vite", "build", "--logLevel", "warn"],
        cwd=work,
        check=True,
    )


BRIDGE = "Riverside Bridge"
FILES = "/collections/bridge/files"
RESEARCH = "/collections/bridge/research"
MINUTES = "City Council minutes — 14 May.pdf"
NAMES = [
    "Bid evaluation report.pdf",
    "Bridge inspection report.pdf",
    MINUTES,
    "Construction contract.pdf",
    "Environmental assessment.pdf",
    "Public consultation report.pdf",
    "Tender notice.pdf",
    "Traffic management plan.pdf",
]
DRAFT = "Tender notice — draft.pdf"
IMPORTED = "2025-06-02T09:15:00Z"
EXTRACTED = "2025-06-03T11:24:00Z"
INVITATION = "doc-example-only-not-a-valid-invitation"
OCR = {
    "engine": "automatic",
    "languages": [],
    "tessdata": None,
    "paddle_model": None,
    "detect_page_orientation": False,
}
COVERAGE = {
    "catalog": "ready",
    "evidence": "ready",
    "unnamed": 0,
    "waiting": 0,
    "partial": 0,
}

AWARD = "The council awarded the construction contract to Willowbank Civil Works for €4.8 million."
VOTE = "The motion passed by eight votes to three, with one abstention."
DOCUMENT = f"""# City Council minutes

**14 May 2025** · Council Chamber, Municipal Hall

## 6. Riverside Bridge — award of contract

The procurement committee presented its evaluation of the three bids received for the replacement of Riverside Bridge. All three bidders met the technical requirements.

{AWARD} The price includes the temporary pedestrian crossing and the removal of the existing deck.

{VOTE}

## 7. Construction schedule

Work will begin in September. The contractor must open the temporary crossing before closing the bridge to traffic. The transport committee will review the diversion plan at its next meeting."""

OVERVIEW_DOCUMENT = f"""## 6. Riverside Bridge — award of contract

The procurement committee reviewed three bids for the new bridge.

{AWARD}

{VOTE}"""


def file(name):
    return {
        "id": "minutes" if name == MINUTES else name,
        "name": name,
        "imported_by": "editor",
        "imported_at": IMPORTED,
        "membership": {"state": "trashed", "by": "editor", "at": EXTRACTED}
        if name == DRAFT
        else {"state": "active"},
        "status": {"status": "selected", "mime": "application/pdf"},
        "partially_indexed": False,
    }


def conversation(document, *, overview):
    def citation(text):
        # The reader highlights UTF-8 byte ranges, not character offsets.
        start = document.encode().index(text.encode())
        return {
            "collection_id": "bridge",
            "file_id": "minutes",
            "file_name": MINUTES,
            "revision": "main",
            "start_byte": start,
            "end_byte": start + len(text.encode()),
        }

    def item(kind, text, **fields):
        transcript.append(
            {
                "key": f"{len(transcript)}-0",
                "kind": kind,
                "text": text,
                "provisional": False,
                "streaming": False,
                "is_error": False,
                "name": "",
                "activity": None,
                "answer_citations": [],
            }
            | fields
        )

    transcript = []
    item(
        "user_text",
        "Who won the Riverside Bridge contract?"
        if overview
        else "Who won the Riverside Bridge contract, and how much was it worth?",
    )
    item(
        "tool_call",
        '{"query":"construction contract"}'
        if overview
        else '{"query":"awarded the construction contract"}',
        name="search_collection",
    )
    hit = {
        "citation": citation(AWARD),
        "segments": [{"text": AWARD, "highlight": True}],
        "match_count": 1,
        "partially_indexed": False,
    }
    item(
        "tool_result",
        "",
        name="search_collection",
        activity={
            "kind": "search",
            "hits": [hit],
            "total_hits": 1,
            "coverage": COVERAGE,
            "more": False,
        },
    )
    item(
        "assistant_text",
        "**Willowbank Civil Works** won the contract for **€4.8 million**. [@1]",
        answer_citations=[["[@1]", {"citation": citation(AWARD), "text": AWARD}]],
    )
    if not overview:
        item("user_text", "Was the vote unanimous?")
        item(
            "assistant_text",
            "No. Eight councillors voted in favour and three voted against. One abstained. [@2]",
            answer_citations=[["[@2]", {"citation": citation(VOTE), "text": VOTE}]],
        )
    return {
        "id": "award",
        "collection_id": "bridge",
        "title": "Riverside Bridge contract",
        "transcript": transcript,
    }


def responses(names, importing, overview):
    document = OVERVIEW_DOCUMENT if overview else DOCUMENT
    chat = conversation(document, overview=overview)
    progress = {
        "collection_id": "bridge",
        "revision": 1,
        "listing_revision": 1,
        "active": bool(importing and importing["active"]),
        "import": importing,
        "reextraction": None,
        "search": COVERAGE,
    }
    return {
        "check_for_update": None,
        "get_provider_status": {
            "vendor": "openai",
            "model": "gpt-4o",
            "protocol": None,
            "base_url": None,
            "has_api_key": True,
            "error": None,
        },
        "list_providers": [
            {
                "vendor": "chatgpt",
                "signed_in": False,
                "protocols": [],
                "models": [
                    {"id": "gpt-6.2-sol", "name": "GPT-6.2 Sol", "protocol": "openai"}
                ],
            },
            {
                "vendor": "openai",
                "signed_in": None,
                "protocols": [
                    {
                        "id": "openai",
                        "default_url": "https://api.openai.com/v1",
                        "requires_key": True,
                    }
                ],
                "models": [{"id": "gpt-4o", "name": "GPT-4o", "protocol": "openai"}],
            },
        ],
        "get_ocr_settings": {
            "preferences": OCR,
            "tesseract_languages": ["eng", "nld", "fra"],
            "paddle_languages": ["eng"],
        },
        "get_collections": [
            {"id": "bridge", "name": BRIDGE, "file_count": len(names)},
            {"id": "budget", "name": "Municipal budget", "file_count": 36},
            {"id": "planning", "name": "Planning applications", "file_count": 124},
        ],
        "get_pipeline_progress": [progress],
        "get_import_failures": [],
        "get_file_extraction": {
            "file_id": "minutes",
            "file": file(MINUTES),
            "revision": "main",
            "current_revision": "main",
            "created_at": EXTRACTED,
            "markdown": document,
            "figures": [],
            "diagnostics": {"method": "ocr"},
        },
        "get_extraction_history": [
            {
                "revision": "main",
                "current": True,
                "available": True,
                "created_at": EXTRACTED,
                "ocr": dict(
                    OCR, engine="tesseract", languages=["eng"], tessdata="best"
                ),
            },
            {
                "revision": "initial",
                "current": False,
                "available": True,
                "created_at": IMPORTED,
                "ocr": OCR,
            },
        ],
        "list_conversations": [
            {"id": chat["id"], "title": chat["title"]},
            {"id": "traffic", "title": "Road closures and diversions"},
            {"id": "bids", "title": "Comparing the three bids"},
        ],
        "load_conversation": chat,
        "get_collection_sharing_status": {
            "sync_running": True,
            "network": "online",
            "connected_peers": 1,
            "known_peers": 1,
            "last_sync": {
                "peer": "2cf83af80b75",
                "finished_at": "2025-06-04T10:32:00Z",
                "entries_received": 3,
                "entries_sent": 5,
                "error": None,
            },
        },
        "share_collection": INVITATION,
    }


def capture(page, work):
    data = {}
    files = {}
    errors = []

    def invoke(command, args=None):
        if command == "get_files":
            rows = [
                row
                for row in files[args["trashed"]]
                if args["query"].lower() in row["name"].lower()
            ]
            return {
                "offset": 0,
                "files": rows[: args["limit"]],
                "total": len(rows),
                "version": "1",
            }
        if command == "get_file_extraction" and args["revision"] == "initial":
            return dict(data[command], revision="initial", created_at=IMPORTED)
        if command not in data:
            errors.append(f"Unexpected Insight command: {command}")
        return data[command]

    # Fulfil requests locally, even when Chromium runs outside the sandbox.
    def serve(route):
        url = urlsplit(route.request.url)
        path = (work / "build" / url.path.lstrip("/")).resolve()
        if url.hostname != "insight.test" or not path.is_relative_to(work / "build"):
            return route.abort()
        route.fulfill(
            path=work / "build/index.html"
            if route.request.is_navigation_request()
            else path
        )

    page.route("**/*", serve)
    page.expose_function("insight", invoke)
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.set_default_timeout(5000)

    def visit(path, names=NAMES, importing=None, overview=False, **overrides):
        nonlocal data, files
        data = responses(names, importing, overview) | overrides
        files = {
            False: [file(name) for name in names],
            True: [file(DRAFT)] if names else [],
        }
        page.goto("https://insight.test" + path)

    def button(name):
        return page.get_by_role("button", name=name, exact=True)

    def shot(name, ready, **options):
        print(name, flush=True)
        ready.wait_for()
        page.mouse.move(0, 0)
        page.evaluate("document.fonts.ready.then(() => true)")
        page.screenshot(path=work / f"{name}.png", animations="disabled", **options)
        if errors:
            raise RuntimeError(errors)

    visit("/collections", get_collections=[])
    shot("collections-empty", page.get_by_text("No collections yet"))
    button("Create collection").click()
    page.get_by_label("Collection name").fill(BRIDGE)
    shot("collections-create", page.get_by_role("dialog"))
    page.keyboard.press("Escape")
    button("Join collection").click()
    shot("collections-join", page.get_by_label("Invitation"))

    visit("/collections")
    shot("collections", page.get_by_text(BRIDGE))

    visit(FILES, names=[])
    shot("files-empty", page.get_by_text("No files yet"))
    batch = {
        "id": 1,
        "active": True,
        "done": 4,
        "total": len(NAMES),
        "failed": 0,
        "skipped": 0,
        "first_error": None,
        "reading": {"name": NAMES[4], "pages_read": 12},
    }
    visit(FILES, names=NAMES[:4], importing=batch)
    shot("files-importing", page.get_by_role("progressbar"))
    batch.update(active=False, done=len(NAMES), failed=1, reading=None)
    visit(
        FILES,
        names=[name for name in NAMES if name != NAMES[4]],
        importing=batch,
        get_import_failures=[{"path": NAMES[4], "message": "Permission denied"}],
    )
    shot("files-import-failure", page.get_by_text("Import failures"))

    visit(FILES)
    shot("files", page.get_by_text(MINUTES))
    for name in NAMES[:2]:
        page.get_by_label("Select " + name).check()
    shot("files-selection", page.get_by_text("2 selected"))
    visit(FILES + "?q=report")
    shot("files-search", page.get_by_text("3 matching files"))
    visit(FILES + "?view=trash")
    shot("files-trash", button("Restore " + DRAFT))

    visit(FILES + "/minutes")
    shot("file-reader", button("Main extraction"))
    button("Main extraction").click()
    shot("file-extractions", page.get_by_role("list", name="Saved extractions"))
    button("Re-extract…").click()
    shot("file-reextract", button("Re-extract"))

    visit(FILES + "/minutes?rev=initial")
    shot("file-previous-extraction", button("Make main"))

    visit(RESEARCH, get_provider_status=None, list_conversations=[])
    shot("research-setup", page.get_by_role("link", name="Open Settings"))

    visit("/settings", get_provider_status=None)
    page.get_by_label("Provider", exact=True).select_option("chatgpt")
    shot("settings-sign-in", button("Sign in with chatgpt"))

    visit("/settings")
    expect(page.get_by_label("Model", exact=True)).to_have_value("gpt-4o")
    page.get_by_text("Advanced settings", exact=True).click()
    shot("settings", page.get_by_label("API endpoint"))
    language = page.get_by_label("Add an OCR language")
    language.select_option("eng")
    language.select_option("nld")
    page.locator("#ocr").evaluate(
        'section => section.scrollIntoView({container: "nearest"})'
    )
    shot("settings-ocr", button("Save OCR preferences"))

    visit(RESEARCH)
    link = page.get_by_role("link", name="[1]", exact=True).first
    shot("research", link)
    page.get_by_text("Searched").click()
    shot("research-activity", page.get_by_text(MINUTES))
    page.get_by_text("Searched").click()
    link.click()
    shot("research-citation", page.locator("mark").filter(has_text=AWARD))
    button("Close source preview").click()
    button("New conversation").click()
    shot("research-new", page.get_by_label("Ask about your files"))

    visit("/collections/bridge/settings")
    shot("collection-settings", button("Create invitation"))
    button("Create invitation").click()
    shot("collection-share", button("Copy"))
    page.keyboard.press("Escape")
    button("Remove collection").click()
    shot("collection-remove", page.get_by_role("dialog"))

    # Keep the first answer and its evidence legible at homepage size.
    page.set_viewport_size({"width": 840, "height": 600})
    visit(RESEARCH, overview=True)
    link.click()
    shot(
        "overview",
        page.locator("mark").filter(has_text=AWARD),
        clip={"x": 0, "y": 0, "width": 840, "height": 378},
        style="* { scrollbar-width: none; }",
    )


def main():
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        build(work)
        with sync_playwright() as pw:
            browser = pw.chromium.connect("ws://127.0.0.1:9222/")
            page = browser.new_page(
                viewport={"width": 1200, "height": 800},
                device_scale_factor=2,
                locale="en-GB",
                timezone_id="UTC",
                reduced_motion="reduce",
            )
            try:
                capture(page, work)
            finally:
                page.close()
                browser.close()
        OUTPUT.mkdir(parents=True, exist_ok=True)
        for image in work.glob("*.png"):
            shutil.copyfile(image, OUTPUT / image.name)


if __name__ == "__main__":
    main()
