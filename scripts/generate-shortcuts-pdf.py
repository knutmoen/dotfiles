#!/usr/bin/env python3
"""Build the Norwegian shortcut handbook with ReportLab.

Usage: python scripts/generate-shortcuts-pdf.py
Dependency: reportlab (install in a virtual environment).
The generator reads configuration as text; it never sources shell files.
"""

import argparse
import json
import re
import tomllib
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, CondPageBreak, Frame, LongTable, PageBreak, PageTemplate, Paragraph,
    Spacer, TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents


ROOT = Path(__file__).resolve().parents[1]
NAVY = colors.HexColor("#17324d")
TEAL = colors.HexColor("#087f8c")
GREY = colors.HexColor("#5b6774")
LIGHT = colors.HexColor("#f0f4f7")


def table(rows):
    def cell(value):
        return str(value).replace("|", r"\|").replace("\n", " ")
    return "\n".join(
        ["| Snarvei eller kommando | Handling |", "| --- | --- |"]
        + [f"| {cell(key)} | {cell(value)} |" for key, value in rows]
    )


def configuration_tables():
    apps = json.loads((ROOT / "stow/hammerspoon/.hammerspoon/apps.json").read_text())
    app_rows = [("Hyper+" + entry["hotkey"][-1], entry["app"])
                for entry in apps.values()]

    config = tomllib.loads((ROOT / "stow/herdr/.config/herdr/config.toml").read_text())
    labels = {
        "goto": "Åpne goto-navigasjon", "new_tab": "Ny tab", "rename_tab": "Gi tab nytt navn",
        "previous_tab": "Forrige tab", "next_tab": "Neste tab", "switch_tab": "Velg tab 1–9",
        "close_tab": "Lukk tab", "settings": "Innstillinger", "workspace_picker": "Velg workspace",
        "new_workspace": "Nytt workspace", "rename_workspace": "Gi workspace nytt navn",
        "close_workspace": "Lukk workspace", "focus_pane_left": "Fokus til ruten til venstre",
        "focus_pane_down": "Fokus til ruten under", "focus_pane_up": "Fokus til ruten over",
        "focus_pane_right": "Fokus til ruten til høyre", "cycle_pane_next": "Neste rute",
        "split_vertical": "Vertikal splitt", "split_horizontal": "Horisontal splitt",
        "resize_mode": "Åpne resize-modus", "zoom": "Maksimer/gjenopprett rute",
        "toggle_sidebar": "Vis/skjul sidepanelet", "close_pane": "Lukk ruten",
        "detach": "Koble fra sesjonen", "reload_config": "Last konfigurasjonen på nytt",
    }

    def key_label(key):
        key = key.replace("prefix+", "Prefix → ").replace("minus", "-")
        return key.replace("ctrl", "Ctrl").replace("alt", "Alt").replace("shift", "Shift").replace("tab", "Tab")

    herdr_rows = []
    for name, value in config["keys"].items():
        if name in {"prefix", "command"}:
            continue
        assert name in labels, f"Add an explanation for Herdr key: {name}"
        values = value if isinstance(value, list) else [value]
        herdr_rows.append((" / ".join(map(key_label, values)), labels[name]))
    for item in config["keys"]["command"]:
        herdr_rows.append((key_label(item["key"]), item["description"] + " — " + item["command"]))

    alias_sections = []
    for name, label in [("common", "Vanlige aliaser"), ("dev", "Utvikling og Maven"), ("work", "Arbeidsprofil")]:
        src = ROOT / f"stow/zsh/.zsh/aliases/{name}.zsh"
        rows = []
        for alias, expansion in re.findall(r"^alias\s+(\S+?)=(.+)$", src.read_text(), re.M):
            if expansion[0] in "\"'" and expansion[-1] == expansion[0]:
                expansion = expansion[1:-1]
            rows.append((alias, expansion))
        alias_sections.append("### " + label + "\n\n" + table(rows))
    alias_sections.append("### Hjelp og Herdr aliaser\n\n" + table([
        ("dfhelp", "dotfiles_help"), ("hd", "herdr --session default")]))

    registry = (ROOT / "stow/zsh/.zsh/git/commands.zsh").read_text()
    dispatch = registry.split("G_COMMAND_DISPATCH=(", 1)[1].split("\n)", 1)[0]
    commands = re.findall(r"^\s*([\w-]+)\s+(g_[\w-]+|bugfix-fra-feature)\s*$", dispatch, re.M)
    help_block = registry.split("G_COMMAND_HELP=(", 1)[1]
    help_text = dict(re.findall(r'^\s*([\w-]+)\s+"(.*)"\s*$', help_block, re.M))
    help_text["rwc"] = "Endre melding: g rwc <nummer> <melding>; 1 er siste commit."
    git_rows = []
    for name, _ in commands:
        desc = help_text.get(name)
        assert desc, f"Missing description for g {name}"
        git_rows.append(("g " + name, desc.replace(r'\"', '"')))

    docker_rows = []
    for filename in ["registry", "core", "compose", "desktop", "tools"]:
        src = ROOT / f"stow/zsh/.zsh/aliases/docker/docker.{filename}.zsh"
        entries = re.findall(r'^__dreg (\S+) "([^"]+)" "([^"]+)" "([^"]+)"', src.read_text(), re.M)
        docker_rows.extend((usage, f"{desc} ({category})") for _, category, usage, desc in entries)

    return {
        "APPS": table(app_rows), "HERDR": table(herdr_rows),
        "ALIASES": "\n\n".join(alias_sections), "GIT": table(git_rows),
        "DOCKER": table(docker_rows),
    }


def register_fonts():
    mac = Path("/System/Library/Fonts/Supplemental")
    linux = Path("/usr/share/fonts/truetype/dejavu")
    if (mac / "Arial.ttf").exists():
        regular, bold, italic = mac / "Arial.ttf", mac / "Arial Bold.ttf", mac / "Arial Italic.ttf"
    else:
        regular, bold, italic = linux / "DejaVuSans.ttf", linux / "DejaVuSans-Bold.ttf", linux / "DejaVuSans-Oblique.ttf"
    for name, path in [("Guide", regular), ("GuideBold", bold), ("GuideItalic", italic)]:
        pdfmetrics.registerFont(TTFont(name, str(path)))
    pdfmetrics.registerFontFamily("Guide", normal="Guide", bold="GuideBold", italic="GuideItalic", boldItalic="GuideBold")


class Handbook(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name == "Heading1":
            label = flowable.getPlainText()
            key = "section-" + label.split()[0]
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(label, key, level=0)
            self.notify("TOCEntry", (0, label, self.page, key))


def generate(output, source):
    register_fonts()
    styles = {}
    styles["Normal"] = ParagraphStyle("Normal", fontName="Guide", fontSize=10.1,
        leading=14.4, textColor=NAVY, spaceAfter=9)
    styles["Title"] = ParagraphStyle("Title", fontName="GuideBold", fontSize=29,
        leading=35, textColor=NAVY, spaceAfter=19)
    styles["Heading1"] = ParagraphStyle("Heading1", fontName="GuideBold", fontSize=21,
        leading=27, textColor=NAVY, spaceAfter=15, keepWithNext=True)
    styles["Heading2"] = ParagraphStyle("Heading2", fontName="GuideBold", fontSize=13,
        leading=17, textColor=TEAL, spaceBefore=11, spaceAfter=9)
    cell_style = ParagraphStyle("Cell", parent=styles["Normal"], fontSize=9.3, leading=12.8, spaceAfter=0,
        splitLongWords=True)
    key_style = ParagraphStyle("KeyCell", parent=cell_style, fontName="GuideBold")
    head_style = ParagraphStyle("TableHead", parent=key_style, textColor=colors.white)
    toc_style = ParagraphStyle("TOC", parent=styles["Normal"], fontSize=11,
        leading=17, spaceBefore=5, leftIndent=0, firstLineIndent=0)

    def para(text, style):
        return Paragraph(escape(text).replace("\n", "<br/>"), style)

    width, height = A4
    margin = 43
    content_width = width - margin * 2
    doc = Handbook(str(output), pagesize=A4, leftMargin=margin, rightMargin=margin,
        topMargin=53, bottomMargin=48, title="Snarveier i dotfiles", author="Dotfiles",
        pageCompression=1)

    def decorate(canvas, document):
        canvas.saveState()
        canvas.setFont("Guide", 8)
        canvas.setFillColor(GREY)
        canvas.drawString(margin, height - 28, "DOTFILES  /  SNARVEIER OG INSTRUKSER")
        canvas.drawString(margin, 27, "11. oktober 2026  •  Komma er Neovim leader  •  Ctrl+a er prefix")
        canvas.drawRightString(width - margin, 27, str(document.page))
        canvas.restoreState()

    doc.addPageTemplates(PageTemplate(id="Guide", frames=[Frame(margin, 48, content_width,
        height - 101, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=decorate))
    story = []
    lines = source.splitlines()
    idx = 0
    cover_done = False
    while idx < len(lines):
        line = lines[idx].strip()
        if not line:
            idx += 1
            continue
        if line.startswith("# "):
            story.extend([Spacer(1, 45), para(line[2:], styles["Title"])])
        elif line.startswith("## "):
            if not cover_done:
                story.append(PageBreak())
                story.append(para("Innhold", styles["Heading2"]))
                toc = TableOfContents()
                toc.levelStyles = [toc_style]
                story.append(toc)
                cover_done = True
                story.append(PageBreak())
            else:
                story.extend([CondPageBreak(180), Spacer(1, 20)])
            story.append(para(line[3:], styles["Heading1"]))
        elif line.startswith("### "):
            story.append(CondPageBreak(105))
            story.append(para(line[4:], styles["Heading2"]))
        elif line.startswith("|"):
            rows = []
            while idx < len(lines) and lines[idx].strip().startswith("|"):
                raw = lines[idx].strip()[1:-1]
                parts = [part.strip().replace(r"\|", "|") for part in re.split(r"(?<!\\)\|", raw)]
                if not all(re.fullmatch(r"[-: ]+", part) for part in parts):
                    rows.append(parts)
                idx += 1
            assert all(len(row) == 2 for row in rows), rows
            rendered = [[para(cell, head_style if n == 0 else (key_style if col == 0 else cell_style))
                for col, cell in enumerate(row)] for n, row in enumerate(rows)]
            block = LongTable(rendered, colWidths=[content_width * .36, content_width * .64],
                repeatRows=1, hAlign="LEFT", spaceAfter=12)
            block.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [LIGHT, colors.white]),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]))
            story.append(block)
            continue
        else:
            paragraph = [line]
            while idx + 1 < len(lines) and lines[idx + 1].strip() and not lines[idx + 1].startswith(("#", "|")):
                idx += 1
                paragraph.append(lines[idx].strip())
            story.append(para(" ".join(paragraph), styles["Normal"]))
        idx += 1
    doc.multiBuild(story)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "docs/snarveier.pdf")
    args = parser.parse_args()
    source = (ROOT / "docs/snarveier.md").read_text()
    for name, content in configuration_tables().items():
        source = source.replace("{{" + name + "}}", content)
    assert not re.search(r"\{\{\w+\}\}", source), "Unresolved content marker"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    generate(args.output, source)
    print(args.output)


if __name__ == "__main__":
    main()
