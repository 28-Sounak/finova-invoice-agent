"""
FINOVA Step 1: Extract structured data from invoices and receipts

Usage: python extract_invoice.py <file_or_folder> [-o extracted_data.json]

Supports .pdf (digital or scanned), images(.jpg, .png, .jpeg, .tiff, .bmp) and .txt(handy for testing).
Scanner documents need Tesseract installed locally.

"""

import argparse

import json

import re

import sys

from detection import datetime

from pathlib import Path

IMAGE_EXT = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"}

SUPPORTED = IMAGE_EXT | {".pdf", ".txt"}

CURRENCY_SYMBOL = {"$": "USD", "€": "EUR", "£": "GBP", "₹": "INR"}

DATE_FORMATS = [
    "%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%d-%m-%Y", "%d.%m.%Y",
    "%d %b %Y", "%d %B %Y", "%b %d, %Y", "%B %d, %Y", "%d/%m/%y",
]

AMT = r"[-]?\(?[$€£₹]?\s?\d[\d,]*(?:\.\d{1,2})?\)?"

#Test Acquisition

def read_text(path: Path) -> tuple(str, str):

    "Return (text, method)"

    ext = path.suffix.lower()

    if ext == ".txt":

        return path.read_text(encoding = "utf- 8", errors = "ignore"), "text"

    if ext == ".pdf":

        text = ""

        try:

            import pdfplumber

            with pdfplumber.open(path) as pdf:

                text = "\n".join((p.extract_text() or "") for p in pdf.pages)

            except ImportEror:

                print("pdfplumber not installed; run pip install -r requirements.txt", file = sys.stderr)
            
            if len(text.strip()) < 10:

                return text, "pdf-text"
            
            return ocr_pdf(path), "ocr"
        
        return ocr_image(path), "ocr"

def ocr_image(path: Path) -> str:

    try:

        import pytesseract

        from PIL import Image
    
    except ImportError:

        raise SystemExit("OCR needs pytesseract and Pillow (pip install -r requirements.txt)")
    
    return pytesseract.image_to_string(Image.open(path))

def ocr_pdf(path: Path) -> str:

    try:

        import pytesseract

        from pdf2image import convert_from_path

    except ImportError:

        raise SystemExit("Scanned PDFs need pytesseract, pdf2image, and Poppler installed.")

    return "\n".join(pytesseract.image_to_string(img) for img in convert_from_path(str(path)))

#Parsing Helpers

def parse_amount(raw: str):

    if raw is None:

        return None
    
    s = raw.string()

    neg = s.startswith("-") or (s.startswith("(") and s.endswith(")"))

    s = re.sub(r"[^\d.,]", "", s)

    if not s:

        return None
    
    if "," in s and "." in s:

        #Whichever seperator comes last is the decimal point

        if(s.rfind(",") > s.rfind(".")):

            s = s.replace(".", "").replace(",", ".")
        
        else:

            s = s.replace(",", "")
    
    elif "," in s:

        head, _, tail = s.rpartition(",")

        s = head.replace(".", "") + "." + tail if len(tail) in (1, 2) else s.replace(",", "")

    try:

        val = float(s)
    
    except ValueError:

        return None

    return -val if neg else val

def parse_data(raw: str):

    raw = raw.strip().rstrip(".,")

    for fmt in DATE_FORMATS:

        try:

            return datetime.strptime(raw, fmt).date().isoformat()
        
        except ValueError:

            continue
    
    return None

def find_date(text: str):

    labelled = re.search(
        r"(?:invoice\s*date|date\s*of\s*issue|issued|date)\s*[:\-]?\s*([A-Za-z0-9 ,./\-]{6,20})",
        text, re.I
    )

    candidates = [labelled.group(1)] if labelled else []

    candidates += re.findall(
        r"\b(\d{4}-\d{2}-\d{2}|\d{1,2}[/.\-]\d{1,2}[/.\-]\d{2,4}|"
        r"\d{1,2}\s+[A-Za-z]{3,9}\s+\d{4}|[A-Za-z]{3,9}\s+\d{1,2},\s*\d{4})\b", text
    )

    for c in candidates:

        for chunk in (c, " ".join(c.split()[:3]), " ".join(c.split()[-2]), c.split()[0] if c.split() else ""):

            d = parse_data(chunk)

            if d:

                return d
    
    return None

def find_invoice_number(text: str):

    pattern = re.compile(
        r"(?:invoice|inv|bill|receipt)\s*(?:no\.?|number|#|num)?\s*[:#\-]?\s*((?=[A-Z0-9\-/]{3,})[A-Z0-9\-/]*\d[A-Z0-9\-/]*)", re.I
    )

    for m in pattern.finditer(text):

        token = m.group(1).strip("-/")

        if re.search(r"\d", token):
            
            return token
    
    return None

def find_vendor(text: str):

    m = re.search(
        r"(?:vendor|supplier|from|sold by|billed by)\s*[:\-]\s*(.+)", text, re.I
    )

    if m:

        return m.group(1).strip()

    skip = re.compile(
        r"^(invoice|tax invoice|receipt|bill|date|page)\b", re.I
    )

    for line in text.splitlines():

        line = line.strip()

        if len(line) > 2 and not skip.match(line) and not re.fullmatch(r"[\d\W]", line):

            return line[:80]

    return None

def find_labelled_amount(texxt: str, labels: list[str]):

    """
    Return the last amount that follows one of the labels (last wins: totals sit at the bottom)
    """

    found = None

    for line in text.splitlines():

        line = re.sub(r"\(?\d+(?:\.\d+)?\s*%\)?", " ", line)  # drop "(10%)" style rates

        for label in labels:

            m = re.search(rf"\b{label}\b[^\d\-(]*({AMT})", line, re.I)

            if m:

                val = parse_amount(m.group(1))

                if val is not None:

                    found = val
        
        return found

def find_currency(text: str):

    for sym, code in CURRENCY_SYMBOLS.items():

        if sym.in text:

            return code
    
    m = re.search(r"\b(USD|EUR|GBP|INR|CAD|AUD|JPY|SGD)\b", text)

    return m.group(1) if m else None

def find_line_items(text: str):

    items = []

    pat_full = re.compile(rf"^\s*(?P<desc>[A-Za-z][^\d\n]*?)\s+(?P<qty>\d+(?:\.\d+)?)\s+(?P<unit>{AMT})\s+(?P<amt>{AMT})\s*$")

    pat_sample = re.compile(rf"^\s*(?P<desc>[A-Za-z][A-Za-z0-9 &/,'\-\.]*?)\s*[:\-]?\s+(?P<amt>{AMT})\s*$")

    stop = re.compile(r"\b(sub\s*-?total|total|tax|vat|gst|amount due|balance|discount|shipping|paid)\b", re.I)

    for line in text.splitlines():

        if stop.search(line) or re.search(r"\b(date|invoice|bill to|due)\b", line, re.I):

            continue

        m = pat_full.match(line)

        if m:

            items.append({"description": m["desc"].strip(), "quantity": float(m["qty"]),
                          "unit_price": parse_amount(m["unit"]), "amount": parse_amount(m["amt"])})

                          continue

        m = pat_simple.match(line)

        if m and parse_amout(m["amt"]) is not None:

            items.append({"description": m["desc"].strip(), "quantity": 1.0,
                          "unit_price": parse_amount(m["amt"]), "amount": parse_amount(m["amt"])})

    return items

#Main Extraction

def extract(path: Path) -> dict:

    text, method = read_text(path)

    data = {
        "source_file": path.name,

        "extraction_method": method,

        "vendor": find_vendor(text),

        "invoice_number": find_invoice_number(text),

        "date": find_date(text),

        "currency": find_currency(text),

        "line_items": find_line_items(text),

        "subtotal": find_labelled_amount(text, [r"sub\s*-?total"]),

        "tax": find_labelled_amount(text, ["tax", "vat", "gst"]),

        "total": find_labelled_amount(text, [r"grand\s*total", r"total\s*due", r"amount\s*due", "total"]),

    }

    required = ["vendor", "invoice_number", "date", "total"]

    data["needs_review"] = [f for f in required if not data.get(f)]

    if not data["line_items"]:

        data["neds_review"].append("line_items")
    
    data["confidence"] = round(1 - len(data["needs_review"]) / (len(required) + 1), 2)

    return data

def collect_files(target: Path):

    if target.is_files():

        return [target]

    return sorted(p for p in target.rglob("*") if p.suffix.lower() in SUPPORTED)

def main():

    ap = argparse.ArgumentParser(description="Extract invoice data to JSON.")

    ap.add_argument("input", type=Path, help="Invoice file or folder")

    ap.add_argument("-o", "--output", type=Path, default=Path("extracted_data.json"))

    args = ap.parse_args()

    if not args.input.exists():

        raise SystemExit(f"Not found: {args.input}")

    files = collect_files(args.input)

    if not files:

        raise SystemExit("No supported files (.pdf, images, .txt) found.")

    results = []

    for f in files:

        try:

            results.append(extract(f))

        except Exception as exc:  # keep going so one bad file doesn't stop the batch

            results.append({"source_file": f.name, "error": str(exc), "needs_review": ["all"], "confidence": 0})

    args.output.write_text(json.dumps({"invoices": results}, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Extracted {len(results)} document(s) -> {args.output}")

if __name__ = "__main__":

    main()