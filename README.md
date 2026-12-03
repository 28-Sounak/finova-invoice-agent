<div align="center">

# 🧾 FINOVA Invoice Agent

**AI-powered invoice processing for your AI agent.**
Extract. Categorize. Audit.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OCR](https://img.shields.io/badge/OCR-Enabled-0A7B83?style=for-the-badge)
![Output](https://img.shields.io/badge/Output-JSON-2E8B57?style=for-the-badge)
![Agensi](https://img.shields.io/badge/Marketplace-Agensi.io-6C4DFF?style=for-the-badge)
![Runs](https://img.shields.io/badge/Runs-Locally-444444?style=for-the-badge)

</div>

---

## ✨ Overview

**FINOVA Invoice Agent** turns invoices and receipts into structured, categorized, audit-ready data, directly from your AI agent. Point your agent at a folder of invoices and it extracts the key details, sorts each expense into a category, and flags anything unusual, so you can skip manual data entry and review only what matters.

This is the agent-skill edition of **FINOVA**, a desktop invoice and expense analysis app. Your agent follows the workflow in `SKILL.md` and runs the bundled Python scripts on your machine.

---

## 🚀 Features

| Capability | What you get |
|---|---|
| 🔍 **Data extraction** | Vendor, invoice number, date, line items, taxes and totals from scanned or digital documents |
| 🏷️ **Expense categorization** | Every line assigned to a clear category (software, travel, utilities, office supplies and more) |
| 🚨 **Anomaly detection** | Duplicate invoices, mismatched totals, unusual amounts and missing fields |
| 📦 **Structured output** | Consistent JSON, ready for spreadsheets, accounting tools or further analysis |

---

## 👥 Who It's For

- Freelancers and consultants
- Small business owners
- Finance and bookkeeping teams
- Developers building expense or document workflows

---

## ⚙️ How It Works

```text
 Invoice files ──▶ Extract (OCR + parsing) ──▶ Categorize ──▶ Detect anomalies ──▶ JSON report
```

1. **Extract**: OCR and parsing pull structured fields from each document.
2. **Categorize**: expenses are mapped using `references/expense-categories.md`.
3. **Detect**: checks from `references/anomaly-rules.md` flag irregularities.
4. **Report**: results follow the format in `references/output-schema.md`.

---

## 📋 Requirements

| Requirement | Details |
|---|---|
| **Python** | [3.x, confirm version] |
| **Packages** | Listed in `scripts/requirements.txt` |
| **OCR engine** | [e.g. Tesseract, confirm which one FINOVA uses], installed locally and available on your `PATH` |

---

## 🛠️ Setup

```bash
# 1. Install Python dependencies
pip install -r scripts/requirements.txt

# 2. Install your OCR engine using your OS package manager
#    or the engine's official installer, then verify it is on PATH
```

---

## 💡 Usage

Ask your agent in plain language:

> *"Process the invoices in `./invoices`, categorize the expenses and flag anything unusual."*

Or run the steps manually:

```bash
python scripts/extract_invoice.py ./invoices
python scripts/categorize_expenses.py extracted_data.json
python scripts/detect_anomalies.py categorized_data.json
```

<details>
<summary><b>📄 Example output (click to expand)</b></summary>

```json
{
  "invoice_number": "INV-0001",
  "vendor": "Example Supplies Ltd",
  "date": "2026-01-15",
  "total": 1180.00,
  "category": "Office Supplies",
  "anomalies": []
}
```

See `examples/` for a full sample output and sample session.

</details>

---

## 📁 Package Contents

```text
finova-invoice-agent/
├── SKILL.md          # Instructions your agent follows
├── README.md         # You are here
├── scripts/          # Extraction, categorization, anomaly detection
├── references/       # Categories, anomaly rules, output schema
└── examples/         # Sample output and session (synthetic data)
```

---

## 🔒 Privacy

Documents are processed **locally** by the bundled scripts.

[If you enable Agensi tools such as file-to-text parsing, documents passed to those tools are sent to them and billed to your Agensi credit. See the [Agensi terms](https://www.agensi.io/terms).]

---

## ⚠️ Limitations

- OCR accuracy depends on scan quality. Low-confidence fields are marked for review.
- Categories and anomaly rules are general-purpose and may need tuning for your business.
- FINOVA is an assistive tool. **Always review extracted figures and flagged items** before relying on them for accounting, tax or compliance decisions.

---

## 📜 Ownership & License

FINOVA is created and owned by **Sounak Banerjee**. This package is listed on [Agensi.io](https://www.agensi.io/) under a non-exclusive license to display and deliver it through the platform.

---

## 📬 Support

Questions or feedback? Reach out at **[sounakbanerjee28@gmail.com]**.

