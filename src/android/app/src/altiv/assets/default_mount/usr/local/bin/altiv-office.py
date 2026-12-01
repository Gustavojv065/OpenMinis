#!/usr/bin/env python3
"""Create editable XLSX from CSV or PPTX from a JSON slide outline."""

import argparse
import csv
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.sax.saxutils import escape
from zipfile import ZipFile, ZIP_DEFLATED

OFFICE = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE = "http://schemas.openxmlformats.org/package/2006"


def package(path, parts, types, relationships):
    with ZipFile(path, "w", ZIP_DEFLATED) as archive:
        for name, body in parts.items():
            archive.writestr(name, body)
        for name, links in relationships.items():
            content = "".join(
                f'<Relationship Id="rId{idx}" Type="{OFFICE}/{kind}" Target="{target}"/>'
                for idx, (kind, target) in enumerate(links, start=1)
            )
            archive.writestr(name, f'<Relationships xmlns="{PACKAGE}/relationships">{content}</Relationships>')
        overrides = "".join(f'<Override PartName="/{name}" ContentType="{kind}"/>' for name, kind in types.items())
        archive.writestr("[Content_Types].xml", f'<Types xmlns="{PACKAGE}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>{overrides}</Types>')


def spreadsheet(source, path):
    namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    parts = {"xl/workbook.xml": f'<workbook xmlns="{namespace}" xmlns:r="{OFFICE}"><sheets><sheet name="Planilha" sheetId="1" r:id="rId1"/></sheets></workbook>'}
    rows = []
    with source.open(encoding="utf-8-sig", newline="") as sheet:
        for index, row in enumerate(csv.reader(sheet, strict=True), start=1):
            if index > 10000 or len(row) > 256:
                raise ValueError("CSV exceeds 10,000 rows or 256 columns")
            if any(len(value) > 32767 for value in row):
                raise ValueError("Cell exceeds 32,767 characters")
            cells = "".join(f'<c t="inlineStr"><is><t xml:space="preserve">{xml_text(value)}</t></is></c>' for value in row)
            rows.append(f'<row r="{index}">{cells}</row>')
    parts["xl/worksheets/sheet1.xml"] = f'<worksheet xmlns="{namespace}"><sheetData>{"".join(rows)}</sheetData></worksheet>'
    package(path, parts, {
        "xl/workbook.xml": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml",
        "xl/worksheets/sheet1.xml": "application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml",
    }, {"_rels/.rels": [("officeDocument", "xl/workbook.xml")], "xl/_rels/workbook.xml.rels": [("worksheet", "worksheets/sheet1.xml")]})


def xml_text(value):
    if not isinstance(value, str) or any(ord(c) < 32 and c not in "\t\n\r" or ord(c) in (0xFFFE, 0xFFFF) for c in value):
        raise ValueError("Text contains characters that cannot be saved in Office XML")
    return escape(value)


def presentation(source, path):
    slides = json.loads(source.read_text(encoding="utf-8-sig"))
    if not isinstance(slides, list) or not 1 <= len(slides) <= 50:
        raise ValueError("Provide a list of 1–50 slide objects")
    presentation_ns = "http://schemas.openxmlformats.org/presentationml/2006/main"
    drawing = "http://schemas.openxmlformats.org/drawingml/2006/main"
    namespaces = f'xmlns:p="{presentation_ns}" xmlns:a="{drawing}" xmlns:r="{OFFICE}"'
    group = '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/>'
    types = {"ppt/presentation.xml": "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"}
    parts = {}
    slide_ids = []
    links = []
    for index, slide in enumerate(slides, start=1):
        if not isinstance(slide, dict) or not isinstance(slide.get("title"), str) or not slide["title"].strip():
            raise ValueError(f"Slide {index} needs a title")
        body = slide.get("body", [])
        if not isinstance(body, list) or len(body) > 7 or len(slide["title"]) > 90:
            raise ValueError(f"Slide {index} exceeds the title or paragraph limit")
        if any(not isinstance(line, str) or len(line) > 110 for line in body):
            raise ValueError(f"Slide {index} has a paragraph longer than 110 characters")
        lines = [slide["title"], *body]
        paragraphs = "".join(f'<a:p><a:r><a:rPr lang="pt-BR" sz="{3200 if idx == 0 else 2200}" b="{1 if idx == 0 else 0}"/><a:t>{xml_text(line)}</a:t></a:r></a:p>' for idx, line in enumerate(lines))
        textbox = f'<p:sp><p:nvSpPr><p:cNvPr id="2" name="Conteúdo"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="600000" y="550000"/><a:ext cx="11000000" cy="5600000"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/>{paragraphs}</p:txBody></p:sp>'
        target = f"slides/slide{index}.xml"
        parts[f"ppt/{target}"] = f'<p:sld {namespaces}><p:cSld><p:spTree>{group}{textbox}</p:spTree></p:cSld></p:sld>'
        types[f"ppt/{target}"] = "application/vnd.openxmlformats-officedocument.presentationml.slide+xml"
        slide_ids.append(f'<p:sldId id="{255 + index}" r:id="rId{index}"/>')
        links.append(("slide", target))
    parts["ppt/presentation.xml"] = f'<p:presentation {namespaces}><p:sldIdLst>{"".join(slide_ids)}</p:sldIdLst><p:sldSz cx="12192000" cy="6858000"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>'
    package(path, parts, types, {"_rels/.rels": [("officeDocument", "ppt/presentation.xml")], "ppt/_rels/presentation.xml.rels": links})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="UTF-8 CSV for XLSX or JSON [{title, body: [text]}] for PPTX")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        writer = {".xlsx": spreadsheet, ".pptx": presentation}.get(args.output.suffix.lower())
        if writer is None or args.source.stat().st_size > 2 * 1024 * 1024:
            raise ValueError("Use .xlsx or .pptx output and input under 2 MiB")
        with NamedTemporaryFile(dir=args.output.parent, prefix=".altiv-office-", delete=False) as pending:
            temporary = Path(pending.name)
        try:
            writer(args.source, temporary)
            os.link(temporary, args.output)
        finally:
            temporary.unlink(missing_ok=True)
    except (ValueError, OSError, csv.Error) as error:
        parser.exit(1, f"{error}\n")
    print(args.output)


if __name__ == "__main__":
    main()
