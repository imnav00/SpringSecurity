from pathlib import Path

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph


SOURCE = Path(r"N:\optimization.docx")
OUTPUT = Path(r"N:\optimization.md")


def iter_blocks(document):
    for child in document.element.body.iterchildren():
        if child.tag.endswith("}p"):
            yield Paragraph(child, document)
        elif child.tag.endswith("}tbl"):
            yield Table(child, document)


def text(value):
    return " ".join(value.replace("\r", " ").replace("\n", " ").split())


def escape_cell(value):
    return text(value).replace("|", r"\|")


def table_to_markdown(table):
    rows = [[escape_cell(cell.text) for cell in row.cells] for row in table.rows]
    if not rows:
        return []

    if len(rows[0]) == 1:
        only = rows[0][0]
        return [f"> {only}" if only else ""]

    widths = [max(3, max(len(row[idx]) for row in rows)) for idx in range(len(rows[0]))]

    def line(row):
        padded = [row[idx].ljust(widths[idx]) for idx in range(len(widths))]
        return "| " + " | ".join(padded) + " |"

    divider = "| " + " | ".join("-" * width for width in widths) + " |"
    return [line(rows[0]), divider, *[line(row) for row in rows[1:]]]


def paragraph_to_markdown(paragraph):
    value = text(paragraph.text)
    if not value:
        return ""

    style = paragraph.style.name
    if style == "Title":
        return f"# {value}"
    if style.startswith("Heading "):
        level = int(style.split()[-1])
        return f"{'#' * (level + 1)} {value}"
    if style.startswith("List Number"):
        return f"1. {value}"
    if style.startswith("List Bullet"):
        return f"- {value}"
    return value


def convert():
    document = Document(SOURCE)
    lines = []
    for block in iter_blocks(document):
        if isinstance(block, Paragraph):
            rendered = paragraph_to_markdown(block)
            if rendered:
                lines.append(rendered)
                lines.append("")
        else:
            rendered = table_to_markdown(block)
            if rendered:
                lines.extend(rendered)
                lines.append("")

    while lines and not lines[-1]:
        lines.pop()

    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(OUTPUT)


if __name__ == "__main__":
    convert()
