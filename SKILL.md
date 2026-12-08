---
name: finova-invoice-agent
description: Extract data from invoices and receipts (PDF, scanned images, text) with OCR, auto-categorize expenses, and flag anomalies such as duplicates and mismatched totals. Use when the user wants to process, audit, organize or summarize invoices, receipts or expense documents. Returns structured JSON and a plain-language summary.
summary: Extract invoice data with OCR, categorize expenses and flag anomalies. Returns clean JSON.
version: 1.0.0
tags:
  - finance
  - invoices
  - ocr
  - expenses
  - accounting
keywords:
  - invoice processing
  - receipt extraction
  - expense categorization
  - anomaly detection
  - duplicate invoices
  - bookkeeping
use_cases:
  - Extract vendor, date, line items and totals from a folder of invoices
  - Categorize business expenses for bookkeeping or reporting
  - Detect duplicate invoices and mismatched totals before payment
---

# FINOVA Invoice Agent

Turn invoices and receipts into structured, categorized, audit-ready data. This skill runs three Python scripts in order: extract, categorize, detect anomalies. All processing happens locally on the user's machine.

## When to use this skill

Use it when the user asks to:
- read, parse or extract data from invoices, bills or receipts
- categorize or organize business expenses
- check invoices for duplicates, errors or unusual amounts
- produce a structured (JSON) or summarized view of a set of invoices

Do not use it for tax advice, bank statement reconciliation, or documents that are not invoices or receipts.

## Requirements

Check these before running anything. If something is missing, tell the user what to install instead of guessing.

- Python 3.9 or newer
- Python packages: `pip install -r scripts/requirements.txt`
- **Tesseract OCR** installed and on PATH (needed for images and scanned PDFs)
- **Poppler** installed and on PATH (needed for scanned PDFs only)

Digital PDFs and `.txt` files work without Tesseract or Poppler.

## Workflow

Run all commands from the skill folder. Replace `<input>` with the invoice file or folder the user provides.

### Step 1: Extract

```bash
python scripts/extract_invoice.py <input> -o extracted_data.json
```

Accepts a single file or a folder (searched recursively). Supported: `.pdf`, `.png`, `.jpg`, `.jpeg`, `.tif`, `.tiff`, `.bmp`, `.txt`. One bad file does not stop the batch; it is recorded with an `error` field.

### Step 2: Categorize

```bash
python scripts/categorize_expenses.py extracted_data.json -o categorized_data.json
```

If the user has their own categories, create a rules JSON file and add `--rules my_rules.json`. See `references/expense-categories.md`.

### Step 3: Detect anomalies

```bash
python scripts/detect_anomalies.py categorized_data.json -o anomaly_report.json
```

Optional: `--tolerance 0.02` sets the relative tolerance for amount checks (default 2%).

## Reading the reference files

Read these only when needed:

- `references/output-schema.md`: when you need the exact JSON fields or are building on the output.
- `references/anomaly-rules.md`: when explaining a flag, or when the user asks how a check works.
- `references/expense-categories.md`: when the user asks about categories or wants to customize them.

## Reporting results to the user

After Step 3, give a short plain-language summary:

1. How many documents were processed and how many were flagged.
2. High-severity flags first, each with the file name and a one-line explanation and suggested action.
3. Medium and low flags, briefly.
4. Any invoice with a non-empty `needs_review` list or low `confidence`. Tell the user which fields could not be read.
5. A category breakdown if the user asked for it (count and total per category).
6. The path to the JSON files so the user can use them elsewhere.

Offer to export results to CSV or a spreadsheet if the user wants.

## Rules

- A flag is a reason to look, not proof of an error or fraud. Never accuse a vendor or person.
- Never invent values for fields that could not be extracted. Report them as unreadable.
- Dates such as `12/11/2026` are read as day/month. Mention this if dates look wrong.
- Totals are in the invoice's own currency. Do not convert or add up different currencies without telling the user.
- Do not send invoice contents to any external service unless the user explicitly asks.
- Remind the user to review extracted figures and flagged items before relying on them for accounting, tax or compliance decisions.

## Troubleshooting

| Problem | Likely cause and fix |
|---|---|
| `OCR needs pytesseract and Pillow` | Run `pip install -r scripts/requirements.txt` |
| `TesseractNotFoundError` | Install Tesseract OCR and make sure it is on PATH |
| Scanned PDF fails | Install Poppler and make sure it is on PATH |
| Many fields in `needs_review` | Poor scan quality. Ask for a clearer file or enter values manually |
| Wrong category | Add keywords with a custom `--rules` file |
| `No supported files found` | Check the path and file types |

## Limitations

- Field extraction uses pattern matching, so unusual layouts may be only partly read.
- Categories and anomaly rules are general-purpose and may need tuning for the user's business.
- Outlier detection needs at least 4 invoices in the same category.