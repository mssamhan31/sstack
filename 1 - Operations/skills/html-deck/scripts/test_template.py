"""Contract checks for the HTML deck layout catalogue and deck engine."""

import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

TEMPLATE = Path(__file__).resolve().parents[1] / "template.html"
INERT_HTML = r"<!--.*?-->|<(?P<raw>script|style)\b[^>]*>.*?</(?P=raw)\s*>"


@pytest.fixture(scope="module")
def template():
    return TEMPLATE.read_text(encoding="utf-8")


def classes(attrs):
    match = re.search(r"""\sclass\s*=\s*(?:"([^"]*)"|'([^']*)')""", attrs, re.I)
    return set((match[1] or match[2] or "").split()) if match else set()


def slides(html):
    pattern = INERT_HTML + r"|<section\b(?P<attrs>[^>]*)>(?P<body>.*?)</section\s*>"
    return [
        match for match in re.finditer(pattern, html, re.I | re.S)
        if match["attrs"] is not None and "slide" in classes(match["attrs"])
    ]


def css_blocks(css):
    # Keep nested rules inside their media block rather than mistaking them for defaults.
    return re.findall(r"([^{}]+)\{((?:[^{}]|\{[^{}]*\})*)\}", css)


def css_rules(css, *, keep_priority=False):
    rules = {}
    for selectors, body in css_blocks(css):
        if selectors.lstrip().startswith("@"):
            continue
        declarations = {
            name: value.strip() if keep_priority else re.sub(r"\s*!\s*important\s*$", "", value.strip())
            for name, value in re.findall(r"([\w-]+)\s*:\s*([^;]+)", body)
        }
        for selector in selectors.split(","):
            rules.setdefault(selector.strip(), {}).update(declarations)
    return rules


@pytest.fixture(scope="module")
def css(template):
    source = re.search(r"<style\b[^>]*>(.*?)</style>", template, re.I | re.S)[1]
    return re.sub(r"/\*.*?\*/", "", source, flags=re.S)


def media_rules(css, query, *, keep_priority=False):
    for selector, body in css_blocks(css):
        if re.fullmatch(query, selector.strip()):
            return css_rules(body, keep_priority=keep_priority)
    pytest.fail(f"Missing CSS block matching {query}")


def test_no_slide_photo_credits(template):
    """DoD 4: keep photo attribution out of slides and their CSS."""
    assert not re.search(r"\bfigcaption\b", template, re.I), "Remove figcaption markup and styles"
    assert not any(
        "credits" in classes(attrs) for attrs in re.findall(r"<table\b([^>]*)>", template, re.I)
    ), "Remove the credits table"
    assert not any(re.search(r"\bphoto\s+credits\b", slide[0], re.I) for slide in slides(template))
    # Skip CSS selectors such as .cover-photo::after; only credit text like "Photo: Name" counts.
    assert not re.search(r"(?<![-.\w])photo\s*:(?!:)", template, re.I), "Remove Photo: credit lines"


def test_agenda_after_cover_is_visible_on_arrival(template):
    """DoD 4: immediately after the cover, show 3–5 agenda points with one highlighted."""
    slide_sections = slides(template)
    assert len(slide_sections) >= 2 and "cover" in classes(slide_sections[0]["attrs"])
    agenda = [
        match for match in re.finditer(
            r"<([ou]l)\b([^>]*)>(.*?)</\1\s*>", slide_sections[1]["body"], re.I | re.S,
        )
        if "agenda" in classes(match[2])
    ]
    assert len(agenda) == 1, "The second slide must have an agenda list"
    items = re.findall(r"<li\b([^>]*)>(.*?)</li\s*>", agenda[0][3], re.I | re.S)
    assert 3 <= len(items) <= 5
    current = [body for attrs, body in items if "now" in classes(attrs)]
    assert len(current) == 1
    assert any("agenda-hl" in classes(attrs) for attrs in re.findall(r"<[\w-]+\b([^>]*)>", current[0]))
    assert not re.search(r"<[\w-]+[^>]*\sdata-step(?=\s|=|/?>)", slide_sections[1]["body"], re.I), (
        "Agenda slide must appear all at once without data-step"
    )
    for slide in slide_sections:
        if "divider" in classes(slide["attrs"]):
            assert not re.search(r"<[\w-]+[^>]*\sdata-step(?=\s|=|/?>)", slide["body"], re.I), (
                "Section divider slides must appear all at once without data-step"
            )


def test_slide_divider_and_contrast_backgrounds(template, css):
    """DoD 4: demonstrate a navy divider and orange contrast on a light grey default."""
    slide_classes = [classes(slide["attrs"]) for slide in slides(template)]
    assert any({"dark", "divider"} <= tokens for tokens in slide_classes), "Missing dark divider"
    assert any("orange" in tokens for tokens in slide_classes), "Missing orange example slide"

    rules = css_rules(css)
    assert rules.get(".slide", {}).get("background") == "var(--panel)"
    orange = rules.get(".slide.orange", {})
    assert orange.get("background") == "var(--orange)"
    headline_colours = [
        declarations["color"] for selector, declarations in rules.items()
        if re.fullmatch(r"\.slide(?:\.[\w-]+)*\s+(?:[\w-]+)?\.headline", selector)
        and "orange" in selector.split()[0].split(".")
        and "color" in declarations
    ]
    if not headline_colours:
        assert orange.get("color") == "var(--navy)", "Use navy text on orange"
        headline_colours = [rules.get(".headline", {}).get("color", orange["color"])]
    assert all(colour == "var(--navy)" for colour in headline_colours), "Use navy headlines on orange"


def test_step_reveal_is_instant_and_check_and_print_show_all_steps(css):
    """DoD 4: steps appear instantly and are visible without clicks in check and print modes."""
    rules = css_rules(css)
    step = rules.get("[data-step]", {})
    assert step.get("visibility") == "hidden"
    assert step.get("transition") == "none"
    assert "translatey" not in step.get("transform", "").lower()
    assert rules.get("[data-step].on", {}).get("visibility") == "visible"
    assert rules.get("body.checking [data-step]", {}).get("visibility") == "visible"
    assert media_rules(css, r"@media\s+print").get("[data-step]", {}).get("visibility") == "visible"


def test_loop_helpers_respect_reduced_motion(css):
    """DoD 4: provide four perpetual loops but stop each when reduced motion is requested."""
    defaults = css_rules(css)
    reduced = media_rules(css, r"@media\s*\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)", keep_priority=True)
    for helper in (".flow", ".pulse", ".bob", ".loop-draw"):
        loop = defaults.get(helper, {})
        assert (
            "infinite" in loop.get("animation", "").split()
            or loop.get("animation-iteration-count") == "infinite"
        ), f"{helper} must define a perpetual animation"
        # A universal reset needs !important to override a named animation class.
        neutralised = any(
            re.fullmatch(r"none(?:\s*!\s*important)?", reduced.get(helper, {}).get(prop, ""))
            or re.fullmatch(r"none\s*!\s*important", reduced.get("*", {}).get(prop, ""))
            for prop in ("animation", "animation-name")
        )
        assert neutralised, f"{helper} must not animate with reduced motion"


def test_engine_guards_missing_slides_labels_and_toc(template):
    """DoD 4: guard empty decks, file-origin history, missing labels and missing ToC entries."""
    script = "\n".join(re.findall(r"<script\b[^>]*>(.*?)</script>", template, re.I | re.S))
    script = re.sub(r"/\*.*?\*/|^\s*//[^\n]*", "", script, flags=re.S | re.M)
    empty = re.search(r"if\s*\(\s*slides\.length\s*===\s*0\s*\)\s*\{((?:[^{}]|\{[^{}]*\})*)\}", script)
    item = r"tocItems\s*\[\s*s\s*\]"
    scroll = r"scrollIntoView\s*\("
    guarded_scroll = (
        rf"{item}\s*\?\.\s*{scroll}",
        rf"(?:if\s*\(\s*{item}\s*\)\s*\{{?|{item}\s*&&)\s*{item}\s*\.\s*{scroll}",
        rf"\b(?:const|let)\s+(\w+)\s*=\s*{item}\s*;?\s*(?:if\s*\(\s*\1\s*\)\s*\{{?\s*\1\s*\.|\1\s*\?\.)\s*{scroll}",
    )
    requirements = {
        "empty-deck early return reporting 'no slides'": (
            empty and "no slides" in empty[1].lower() and re.search(r"\breturn\b", empty[1])
        ),
        "history.replaceState inside try/catch": re.search(
            r"\btry\s*\{(?:[^{}]|\{[^{}]*\})*?\bhistory\.replaceState\s*\((?:[^{}]|\{[^{}]*\})*\}\s*catch\b",
            script,
        ),
        "empty label fallback": re.search(r"""s\.dataset\.label\s*\|\|\s*s\.dataset\.section\s*\|\|\s*(?:''|"")""", script),
        "ToC item guard before scrollIntoView": any(re.search(pattern, script) for pattern in guarded_scroll),
    }
    missing = [requirement for requirement, present in requirements.items() if not present]
    assert not missing, f"Missing JS guards: {', '.join(missing)}"


def find_browser():
    browsers = (("chrome", "Google/Chrome"), ("msedge", "Microsoft/Edge"))
    for name, subdir in browsers:
        executable = shutil.which(name)
        if executable:
            return executable
        for env_var in ("ProgramFiles", "ProgramFiles(x86)", "ProgramW6432", "LOCALAPPDATA"):
            if root := os.environ.get(env_var):
                path = Path(root) / subdir / "Application" / f"{name}.exe"
                if path.is_file():
                    return str(path)
    return None


def test_empty_deck_reports_no_slides_without_crashing(template, tmp_path):
    """DoD 4 and 6: an empty deck must initialise safely and report its state in headless check mode."""
    browser = find_browser()
    if browser is None:
        pytest.skip("Headless Edge or Chrome not found")

    for slide in reversed(slides(template)):
        template = template[:slide.start()] + template[slide.end():]
    deck = tmp_path / "empty deck.html"
    deck.write_text(template, encoding="utf-8")
    result = subprocess.run(
        [
            browser, "--headless=new", "--dump-dom", "--enable-logging=stderr",
            "--no-first-run", "--disable-background-networking", "--virtual-time-budget=2000",
            f"--user-data-dir={tmp_path / 'browser-profile'}", f"{deck.as_uri()}?check",
        ],
        capture_output=True, encoding="utf-8", errors="replace", timeout=30,
    )

    assert result.returncode == 0, result.stderr
    rendered = re.sub(INERT_HTML, "", result.stdout, flags=re.I | re.S)
    text = re.sub(r"<[^>]*>", " ", rendered)
    uncaught = [line for line in result.stderr.splitlines() if "Uncaught" in line]
    report = re.search(r"\bno\s+slides\b", text, re.I)
    assert report and not uncaught, (
        f"Rendered 'no slides': {bool(report)}. Uncaught JS errors: {'; '.join(uncaught) or 'none'}"
    )
