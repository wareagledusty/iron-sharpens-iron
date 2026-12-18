"""Build the Iron Sharpens Iron worksheet PDF.

    python3 build_worksheet.py                          # blank, fillable: worksheet.yaml as shipped
    python3 build_worksheet.py my-week.yaml --pdf out.pdf

The words come from the guide's text (words.yaml); the answers come
from a worksheet YAML (template: worksheet.yaml). A blank answer prints an empty box that is a
fillable PDF field and has ruled lines for handwriting; a filled answer prints the member's words.
"""
import argparse, re, sys
from pathlib import Path
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

HERE = Path(__file__).resolve().parent
WORDS = HERE / "words.yaml"
FONT_DIR = HERE / "fonts"
WORDMARK = {"arcqus-group": "ARCQUS GROUP", "arcqus-ai": "ARCQUS.AI"}
DASHES = re.compile(r"[\u2014\u2013]| - ")


def plain(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s or "")
    return re.sub(r"\*\*?(.+?)\*\*?", r"\1", s)


def split_lead(s):
    m = re.match(r"\*\*(.+?)\*\*\s*(.*)", s)
    return (m.group(1), m.group(2)) if m else ("", s)


def yn(v):
    if v is None or v == "":
        return None
    if isinstance(v, bool):
        return v
    v = str(v).strip().lower()
    if v in ("yes", "y", "true", "done"):
        return True
    if v in ("no", "n", "false"):
        return False
    return None  # anything else (partly, unsure) stays blank: done is yes or no


def words():
    t = yaml.safe_load(WORDS.read_text())
    rows = []
    for r in t["discuss"]["rows"]:
        lead, text = split_lead(r["text"])
        rows.append({"lead": lead, "text": text, "time": r["time"]})
    t["discuss"]["rows"] = rows
    t["discuss"]["pressing_lead"], t["discuss"]["pressing"] = split_lead(t["discuss"]["pressing"])
    t["commit"]["midweek_lead"], t["commit"]["midweek"] = split_lead(t["commit"]["midweek"])
    return t


def answers(path):
    a = yaml.safe_load(Path(path).read_text()) if path else yaml.safe_load((HERE / "worksheet.yaml").read_text())
    b, p, c = a["before_week_one"], a["prep"], a["commit"]
    b["goals"] = (list(b.get("goals") or []) + ["", "", ""])[:3]
    p["next_week"] = (list(p.get("next_week") or []) + [{}] * 3)[:3]
    p["number_one"]["done"] = yn(p["number_one"].get("done"))
    c["midweek_text_sent"] = yn(c.get("midweek_text_sent"))
    # A whole number 1 to 10 fills a circle; anything else ("6 or 7") prints in the member's words.
    r = p.get("rating")
    p["rating_words"] = ""
    if r in (None, ""):
        p["rating"] = None
    elif str(r).strip().isdigit() and 1 <= int(str(r).strip()) <= 10:
        p["rating"] = int(str(r).strip())
    else:
        p["rating"], p["rating_words"] = 0, str(r)
    return a


def strings(node):
    if isinstance(node, dict):
        for v in node.values():
            yield from strings(v)
    elif isinstance(node, list):
        for v in node:
            yield from strings(v)
    elif isinstance(node, str):
        yield node


def build(answers_path=None, pdf_path="worksheet.pdf", html_path=None):
    from weasyprint import HTML
    t, a = words(), answers(answers_path)
    bad = [s for s in strings(t) if DASHES.search(s)]
    if bad:
        raise SystemExit("em dash, en dash or spaced hyphen in the guide words:\n" + "\n".join(bad))
    brand = a.get("brand") or "arcqus-group"
    who = f"  ·  {a['member']}" if a.get("member") else ""
    ctx = {"t": t, "a": a, "b": a["before_week_one"], "p": a["prep"], "c": a["commit"],
           "wordmark": WORDMARK[brand], "font_dir": FONT_DIR.as_uri(),
           "labels": {"partner_number_one": "Your partner's #1"},
           "footer_left": f"{t['title']}\u2122 Worksheet{who}  ·  {t['notice']}".replace('"', '\\"'),
           "footer_right": "V1  ·  "}
    env = Environment(loader=FileSystemLoader(str(HERE)), autoescape=select_autoescape(["html"]))
    html = env.get_template("worksheet.html").render(**ctx)
    if html_path:
        Path(html_path).write_text(html)
    doc = HTML(string=html, base_url=str(HERE)).render()
    doc.write_pdf(pdf_path, pdf_forms=True)
    return len(doc.pages)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("answers", nargs="?", help="a worksheet YAML; default is the blank template")
    ap.add_argument("--pdf", default="worksheet.pdf")
    ap.add_argument("--html")
    args = ap.parse_args()
    print(f"Built {build(args.answers, args.pdf, args.html)} page(s): {args.pdf}")
