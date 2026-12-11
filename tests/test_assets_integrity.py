"""SVG XML, JSON manifest & TUI syntax integrity tests for media-assets."""
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_svgs_parse_as_valid_xml():
    svgs = list(ROOT.rglob("*.svg"))
    assert len(svgs) >= 1
    for svg in svgs:
        if ".git" in svg.parts:
            continue
        assert svg.stat().st_size > 0
        ET.fromstring(svg.read_text(encoding="utf-8"))


def test_json_manifests_valid_and_non_empty():
    for jf in sorted((ROOT / "public" / "assets").glob("*.json")):
        data = json.loads(jf.read_text(encoding="utf-8"))
        assert data, f"Empty JSON manifest: {jf.name}"


def test_tui_wrapper_syntax():
    tui = ROOT / "bin" / "media-assets-tui"
    if tui.is_file():
        head = tui.read_text(encoding="utf-8", errors="ignore").splitlines()[0]
        if "python" in head:
            r = subprocess.run(["python3", "-m", "py_compile", str(tui)], capture_output=True, text=True)
            assert r.returncode == 0, r.stderr
        elif "bash" in head or "/sh" in head:
            r = subprocess.run(["bash", "-n", str(tui)], capture_output=True, text=True)
            assert r.returncode == 0, r.stderr
