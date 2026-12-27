"""Extract public IEEE ROBIO 2026 paper listings from the official programme digest."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
from urllib.request import urlopen

import pymupdf


HOME = "https://www.robio2026.org/"
DIGEST = HOME + "ROBIO2026-Program.pdf"
PAGES = [*range(28, 41), *range(42, 62)]


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def clean(value):
    return " ".join(value.split())


def lines(page):
    """Use the document's reading order and the font roles of its paper tables."""
    flags = pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES
    for block in page.get_text("dict", flags=flags)["blocks"]:
        for line in block.get("lines", []):
            spans = [s for s in line["spans"] if s["text"].strip()]
            if not spans:
                continue
            first = spans[0]
            x, y = first["bbox"][:2]
            if x >= 290 and y > 760:  # footer page number
                continue
            yield x, first["font"], clean("".join(s["text"] for s in line["spans"]))


def programme_rows(parts):
    rows = []
    for x, font, value in parts:
        if font == "TimesNewRomanPSMT":
            if x < 100:
                check(value.isdigit(), value)
                rows.append({"id": value, "title": [], "authors": []})
            else:
                check(x < 170 and "slot" not in rows[-1], value)
                rows[-1]["slot"] = value
        elif font == "TimesNewRomanPS-BoldMT":
            rows[-1]["title"].append(value)
        elif font in {"TimesNewRomanPS-ItalicMT", "SimSun"}:
            rows[-1]["authors"].append(value)
        else:
            check(font.startswith("Calibri"), font)
    return rows


def parse_page(doc, number):
    parts = list(lines(doc[number - 1]))
    poster = number >= 42
    if poster:
        code, session, kind = "PS", "Poster session", "Poster"
        room, day, period = "Banquet Hall", "17", "14:00–18:00"
    else:
        heading = re.fullmatch(r"(Award|Regular) Session \(([A-Z]+-\d+)\)(?:: (.+))?", parts[0][2])
        check(heading, parts[0][2])
        name, code, topic = heading.groups()
        kind = "Award session" if name == "Award" else "Regular"
        session = topic or f"Award session {code}"
        room, date, period = (item.strip() for item in parts[1][2].split("|"))
        match = re.fullmatch(r"\w+, December (1[789]), 2026", date)
        check(match, date)
        day = match.group(1)

    for row in programme_rows(parts):
        title = re.sub(r"(?<=[-–‑]) ", "", " ".join(row["title"]))
        authors = re.split(r",\s+| and ", " ".join(row["authors"]))
        check(title and authors and all(authors), row["id"])
        slot = row["slot"]
        if poster:
            check(re.fullmatch(r"\d+-\d+", slot), slot)
            time = period
        else:
            check(re.fullmatch(r"\d\d:\d\d-\d\d:\d\d", slot), slot)
            check(period[:5] <= slot[:5] < slot[-5:] <= period[-5:], slot)
            time = slot.replace("-", "–")
        paper = {
            "id": row["id"],
            "title": title,
            "authors": authors,
            "session": session,
            "code": code,
            "date": "2026-12-" + day,
            "time": time,
            "room": room,
            "type": kind,
            "url": HOME,
        }
        if poster:
            paper["presentation"] = f"Poster {slot}"
        yield paper


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--digest", type=Path, help="Local copy of the official programme digest")
    args = parser.parse_args()
    if args.digest:
        raw = args.digest.read_bytes()
    else:
        with urlopen(DIGEST, timeout=90) as response:
            raw = response.read()
    with pymupdf.open(stream=raw, filetype="pdf") as doc:
        check(len(doc) == 62 and "IEEE ROBIO 2026" in clean(doc[0].get_text()), "Check source edition")
        check("Banquet Hall | Thursday, December 17, 2026 | 14:00–18:00" in clean(doc[40].get_text()),
              "Check poster session details")
        papers = [p for n in PAGES for p in parse_page(doc, n)]
    for key in ("id", "title"):
        check(len(papers) == len({p[key].casefold() for p in papers}) == 456, key)
    counts = Counter(p["type"] for p in papers)
    check(counts == {"Award session": 20, "Regular": 120, "Poster": 316}, counts)
    check(len({p["code"] for p in papers}) == 14, "Session count")
    check(len({p["presentation"] for p in papers if "presentation" in p}) == 316, "Poster IDs")
    check(sum(len(p["authors"]) for p in papers) == 2248, "Author credits")
    payload = json.dumps(papers, ensure_ascii=False, indent=2) + "\n"
    check(not re.search(r"@|\.pdf|<|>|\ufffd", payload, re.I), "Unexpected content")
    Path(__file__).with_name("data.json").write_text(payload, encoding="utf-8", newline="\n")
    print(len(papers), "unique programme papers", dict(counts))


if __name__ == "__main__":
    main()
