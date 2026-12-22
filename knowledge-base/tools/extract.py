"""Render the originals in raw/ to plain text in sources/, with numbered paragraphs, so that they can be read and cited.

    python tools/extract.py            render every deposit that has no rendering yet
    python tools/extract.py K03 D12    render (again) only these IDs

Each deposit <ID> becomes sources/<ID>.md: a short header, then the text, one paragraph per numbered line (¶1, ¶2 ...).
A page in kb/ cites a passage as <ID>¶<n>, for example M03¶12 for paragraph 12 of meeting 3. sources/ can always be
made again from raw/, so a rendering is never edited by hand; a fault in it is fixed here, in the script.

What each kind of file becomes:
  .pdf            the text of each page (pypdf), cut into paragraphs where a line ends a sentence before the page's
                  edge; a scanned PDF without a text layer gives nothing, and says so
  .docx           paragraphs, tables, text boxes, headers, footnotes and comments (python-docx)
  .pptx           each slide's text, tables, charts, grouped objects and speaker notes, under a heading per slide
                  (python-pptx). Pictures in a .docx or .pptx are counted, not read
  .xlsx           each sheet, one paragraph per row, a computed cell with its formula (openpyxl)
  .vtt            a Teams transcript: its cues joined into paragraphs. The labels of the speakers become "Speaker 1",
                  "Speaker 2" unless the option --keep-speakers is given. This does not make a transcript anonymous:
                  names that are spoken in the text remain, and the original in raw/ keeps every name
  .eml            the headers, the text and the names of the attachments of an e-mail; a message that exists only as
                  a web page (HTML) is turned into plain text
  .txt .md .csv   copied, one paragraph per block of lines
  anything else   listed in the header as not rendered; the agent reads it directly if it can

The four packages for the first four kinds are installed once with:
    python -m pip install pypdf python-docx python-pptx openpyxl
"""
import datetime
import email
import email.policy
import html.parser
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW, SOURCES = os.path.join(ROOT, "raw"), os.path.join(ROOT, "sources")
MANIFEST = os.path.join(RAW, "MANIFEST.md")
ROW_RE = re.compile(r"^\| `([^`]+)` \| `([^`]+)` \| (.*?) \| (.*?) \|")
MISSING = "python -m pip install pypdf python-docx python-pptx openpyxl"


def need(module):
    try:
        return __import__(module)
    except ImportError:
        sys.exit(f"the package for this kind of file is not installed. Install the four packages once with:\n    {MISSING}")


def blocks(text):
    return [b.strip() for b in re.split(r"\n\s*\n", text.replace("\r\n", "\n")) if b.strip()]


def page_blocks(text):
    """The paragraphs of a PDF page. A PDF stores the places of words, not paragraphs, so they are found again:
    from the empty lines where those make sense; otherwise at a line that ends a sentence and is clearly shorter
    than the longest lines; and in a page stored word by word, after about 500 characters at the end of a sentence."""
    found = blocks(text)
    if len(found) > 1 and len(text.split()) / len(found) >= 12:
        return found
    lines = [" ".join(l.split()) for l in text.splitlines() if l.strip()]
    if not lines:
        return []
    ends = re.compile(r"[.:!?)\]][\"'”’»]?$")
    if len(found) > 1 and sum(len(l) for l in lines) / len(lines) < 40:
        out, part = [], ""
        for word in " ".join(lines).split():
            part += (" " if part else "") + word
            if len(part) > 500 and ends.search(word):
                out, part = out + [part], ""
        return out + ([part] if part else [])
    longest = max(len(l) for l in lines)
    out, part = [], []
    for l in lines:
        part.append(l)
        if ends.search(l) and (len(l) < 0.85 * longest or len(" ".join(part)) > 900):
            out.append("\n".join(part))
            part = []
    return out + (["\n".join(part)] if part else [])


class PageText(html.parser.HTMLParser):
    """The readable text of a web page: a new line for each block, nothing from scripts and style sheets."""
    BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "table", "blockquote"}

    def __init__(self):
        super().__init__()
        self.parts, self.hidden = [], 0

    def handle_starttag(self, tag, attrs):
        self.hidden += tag in ("script", "style", "head")
        if tag in self.BLOCK:
            self.parts.append("\n" if tag in ("br", "tr", "li") else "\n\n")

    def handle_endtag(self, tag):
        self.hidden -= tag in ("script", "style", "head") and self.hidden > 0
        if tag in self.BLOCK - {"br", "tr", "li"}:
            self.parts.append("\n\n")

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(re.sub(r"\s+", " ", data))


def page_text(source):
    reader = PageText()
    reader.feed(source)
    return re.sub(r"[ \t]*\n[ \t]*", "\n", "".join(reader.parts))


def pdf(path):
    pypdf = need("pypdf")
    out = []
    for i, page in enumerate(pypdf.PdfReader(path).pages, 1):
        t = page.extract_text() or ""
        out.append(("h", f"Page {i}"))
        out += [("p", b) for b in page_blocks(t)] or [("p", "(no text layer on this page)")]
    return out


def docx(path):
    """Paragraphs, tables, text boxes, headers, footnotes and comments, in the order of the file."""
    need("docx")
    import docx as d
    from docx.oxml import parse_xml
    from lxml import etree
    doc, out, pictures = d.Document(path), [], 0

    def name(el):
        return etree.QName(el).localname if isinstance(el.tag, str) else ""

    def text(p):
        got, boxes, stack = [], [], [p]
        while stack:
            el = stack.pop()
            kind = name(el)
            if kind == "txbxContent":
                boxes.append(el)
            elif kind == "t":
                got.append(el.text or "")
            elif kind in ("tab", "br", "cr"):
                got.append(" ")
            elif kind not in ("Fallback", "pPr"):  # Fallback repeats a text box for old versions of Word
                stack.extend(reversed(el))
        return "".join(got).strip(), boxes

    def walk(el, label=""):
        for child in el:
            kind = name(child)
            if kind == "p":
                words, boxes = text(child)
                if words:
                    out.append(("p", label + words))
                for box in boxes:
                    walk(box, "Text box: ")
            elif kind == "tbl":
                out.append(("p", "Table:"))
                for row in child.iter("{*}tr"):
                    if next(row.iterancestors("{*}tbl")) is child:
                        cells = [" ".join(filter(None, (text(p)[0] for p in cell.iter("{*}p"))))
                                 for cell in row.iterchildren("{*}tc")]
                        out.append(("p", " | ".join(cells)))
            elif kind in ("sdt", "sdtContent", "ins", "footnote", "endnote", "comment"):
                walk(child, label)

    walk(doc.element.body)
    pictures = sum(1 for _ in doc.element.body.iter("{*}blip"))
    if pictures:
        out.append(("p", f"[Not read here: {pictures} pictures]"))
    seen = set()
    for rel in doc.part.rels.values():
        kind = rel.reltype.rsplit("/", 1)[-1]
        if kind in ("header", "footer", "footnotes", "endnotes", "comments") and not rel.is_external:
            before = len(out)
            walk(parse_xml(rel.target_part.blob))
            added = [x for x in out[before:] if x not in seen]
            seen.update(added)
            out[before:] = [("h", kind.capitalize())] + added if added else []
    return out


def pptx(path):
    """Each slide's text, tables, charts, grouped objects and notes."""
    need("pptx")
    from pptx import Presentation

    def shapes(group):
        for shape in group:
            if hasattr(shape, "shapes"):      # a group: its members may be groups again
                yield from shapes(shape.shapes)
            else:
                yield shape

    out = []
    for i, slide in enumerate(Presentation(path).slides, 1):
        out.append(("h", f"Slide {i}"))
        unread = 0
        for shape in shapes(slide.shapes):
            if shape.has_text_frame:
                if shape.text_frame.text.strip():
                    out.append(("p", shape.text_frame.text.strip()))
            elif getattr(shape, "has_table", False) and shape.has_table:
                out.append(("p", "Table:"))
                for row in shape.table.rows:
                    out.append(("p", " | ".join(c.text.strip() for c in row.cells)))
            elif getattr(shape, "has_chart", False) and shape.has_chart:
                try:
                    out.append(("p", "Chart:"))
                    for plot in shape.chart.plots:
                        names = [str(c) for c in plot.categories]
                        for series in plot.series:
                            values = list(series.values)
                            out.append(("p", f"{series.name}: " + ", ".join(
                                f"{n} = {v}" for n, v in zip(names or range(1, len(values) + 1), values))))
                except Exception:             # a kind of chart that python-pptx does not know
                    unread += 1
            else:
                unread += 1
        if unread:
            out.append(("p", f"[Not read here: {unread} pictures or drawings]"))
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame is not None \
                and slide.notes_slide.notes_text_frame.text.strip():
            out.append(("p", "Notes: " + slide.notes_slide.notes_text_frame.text.strip()))
    return out


def xlsx(path):
    openpyxl = need("openpyxl")
    values = openpyxl.load_workbook(path, data_only=True)
    formulas = openpyxl.load_workbook(path, data_only=False)
    out = []
    for ws in values.worksheets:
        out.append(("h", f"Sheet {ws.title}"))
        wf = formulas[ws.title]
        for row in wf.iter_rows():
            cells = []
            for fc in row:
                f = fc.value
                if f is None:
                    continue
                v = ws[fc.coordinate].value
                if isinstance(f, str) and f.startswith("="):
                    shown = "(not calculated: open and save the file in Excel)" if v is None else v
                    cells.append(f"{fc.coordinate} = {shown} (formula {f})")
                else:
                    cells.append(f"{fc.coordinate} = {f}")
            if cells:
                out.append(("p", "; ".join(cells)))
    return out


def vtt(path, keep):
    text = open(path, encoding="utf-8-sig", errors="replace").read()
    turns, last = [], None
    for cue in re.split(r"\n\s*\n", text):
        lines = [l for l in cue.splitlines() if l.strip() and "-->" not in l and l.strip() != "WEBVTT" and not l.strip().isdigit()]
        if not lines:
            continue
        line = " ".join(lines)
        m = re.match(r"<v ([^>]+)>(.*?)(</v>)?$", line)
        speaker, said = (m.group(1), m.group(2)) if m else (None, line)
        said = re.sub(r"<[^>]+>", "", said).strip()
        if speaker == last and turns:
            turns[-1][1] += " " + said
        else:
            turns.append([speaker, said])
            last = speaker
    labels = {}
    out = []
    for speaker, said in turns:
        if keep and speaker:
            out.append(("p", f"{speaker}: {said}"))
        elif speaker:
            labels.setdefault(speaker, f"Speaker {len(labels) + 1}")
            out.append(("p", f"{labels[speaker]}: {said}"))
        else:
            out.append(("p", said))
    return out


def eml(path):
    msg = email.message_from_binary_file(open(path, "rb"), policy=email.policy.default)
    out = [("p", f"{h}: {msg[h]}") for h in ("From", "To", "Cc", "Date", "Subject") if msg[h]]
    body = msg.get_body(preferencelist=("plain", "html"))
    if body:
        text = body.get_content()
        out += [("p", b) for b in blocks(page_text(text) if body.get_content_type() == "text/html" else text)]
    else:
        out.append(("p", "(no text found in this message; open the original)"))
    names = [a.get_filename() for a in msg.iter_attachments() if a.get_filename()]
    if names:
        out.append(("p", "Attachments, not rendered here: " + "; ".join(names)))
    return out


def plain(path):
    return [("p", b) for b in blocks(open(path, encoding="utf-8-sig", errors="replace").read())]


def render(id_, dest, original, what, keep):
    path = os.path.join(ROOT, dest)
    ext = os.path.splitext(path)[1].lower()
    readers = {".pdf": pdf, ".docx": docx, ".pptx": pptx, ".xlsx": xlsx, ".eml": eml,
               ".txt": plain, ".md": plain, ".csv": plain}
    if ext == ".vtt":
        items = vtt(path, keep)
    elif ext in readers:
        items = readers[ext](path)
    else:
        items = None
    today = datetime.date.today().isoformat()
    lines = [f"# {id_}: {what}", "",
             f"Rendered from `{dest}` (originally *{original}*) by `tools/extract.py` on {today}. "
             f"Cite a passage as {id_}¶<n>. Never edit this file; render it again instead.", ""]
    if items is None:
        lines.append(f"Not rendered: the script does not read {ext} files. The agent reads the original directly if it can.")
    else:
        n = 0
        for kind, text in items:
            if kind == "h":
                lines += [f"## {text}", ""]
            else:
                n += 1
                lines += [f"¶{n} {text}", ""]
    os.makedirs(SOURCES, exist_ok=True)
    with open(os.path.join(SOURCES, f"{id_}.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    print(f"rendered {id_} -> sources/{id_}.md")


def main():
    args = sys.argv[1:]
    keep = "--keep-speakers" in args
    wanted = {a.upper() for a in args if not a.startswith("--")}
    if not os.path.exists(MANIFEST):
        print("no deposits yet")
        return 0
    for line in open(MANIFEST, encoding="utf-8"):
        m = ROW_RE.match(line)
        if not m:
            continue
        id_, dest, original, what = m.groups()
        if wanted and id_ not in wanted:
            continue
        if not wanted and os.path.exists(os.path.join(SOURCES, f"{id_}.md")):
            continue
        render(id_, dest, original, what, keep)
    return 0


if __name__ == "__main__":
    sys.exit(main())
