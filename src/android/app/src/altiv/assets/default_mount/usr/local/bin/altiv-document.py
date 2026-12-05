#!/usr/bin/env python3
"""Export UTF-8 text as a paginated PDF or an editable Word document."""

import argparse
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.etree import ElementTree as XML
from xml.sax.saxutils import escape
from zipfile import ZIP_DEFLATED, ZipFile


WORD = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
OFFICE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def write_docx(path: Path, title: str, text: str) -> None:
    XML.register_namespace("w", WORD)
    document = XML.Element(f"{{{WORD}}}document")
    body = XML.SubElement(document, f"{{{WORD}}}body")

    for index, line in enumerate([title, *text.splitlines()]):
        paragraph = XML.SubElement(body, f"{{{WORD}}}p")
        run = XML.SubElement(paragraph, f"{{{WORD}}}r")
        if index == 0:
            properties = XML.SubElement(run, f"{{{WORD}}}rPr")
            XML.SubElement(properties, f"{{{WORD}}}b")
            XML.SubElement(properties, f"{{{WORD}}}sz", {f"{{{WORD}}}val": "32"})
        contents = XML.SubElement(run, f"{{{WORD}}}t", {
            "{http://www.w3.org/XML/1998/namespace}space": "preserve",
        })
        contents.text = line

    with ZipFile(path, "w", ZIP_DEFLATED) as package:
        package.writestr("[Content_Types].xml", """<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>
""")
        package.writestr("_rels/.rels", f"""<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="{OFFICE_REL}/officeDocument" Target="word/document.xml"/>
</Relationships>
""")
        package.writestr("word/document.xml", XML.tostring(document, encoding="utf-8", xml_declaration=True))


def write_pdf(path: Path, title: str, text: str) -> None:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

    font_name = "Helvetica"
    for directory in ("/usr/share/fonts/dejavu", "/usr/share/fonts/ttf-dejavu",
                      "/usr/share/fonts/truetype/dejavu"):
        font_path = Path(directory) / "DejaVuSans.ttf"
        if font_path.is_file():
            pdfmetrics.registerFont(TTFont("DejaVu", str(font_path)))
            font_name = "DejaVu"
            break
    heading = ParagraphStyle("heading", fontName=font_name, fontSize=18, leading=24, spaceAfter=14)
    paragraph = ParagraphStyle("body", fontName=font_name, fontSize=11, leading=16)
    blocks = [Paragraph(escape(title), heading)]
    for line in text.splitlines():
        blocks.append(Paragraph(escape(line), paragraph) if line.strip() else Spacer(1, 12))
    SimpleDocTemplate(str(path), pagesize=A4, title=title).build(blocks)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="UTF-8 plain-text input")
    parser.add_argument("output", type=Path, help="New .docx or .pdf file")
    parser.add_argument("--title", required=True)
    args = parser.parse_args()
    writer = {".docx": write_docx, ".pdf": write_pdf}.get(args.output.suffix.lower())
    if writer is None:
        parser.error("output extension must be .docx or .pdf")
    if not args.title.strip():
        parser.error("title must contain text")

    try:
        text = args.source.read_text(encoding="utf-8")
        if any(ord(character) < 32 and character not in "\t\n\r" for character in args.title + text):
            parser.error("source or title contains an invalid control character")
        with NamedTemporaryFile(dir=args.output.parent, prefix=".altiv-document-", delete=False) as pending:
            temporary = Path(pending.name)
        try:
            writer(temporary, args.title, text)
            os.link(temporary, args.output)
        finally:
            temporary.unlink(missing_ok=True)
    except (OSError, UnicodeError, ImportError) as error:
        parser.exit(1, f"{error}\n")
    print(args.output)


if __name__ == "__main__":
    main()
