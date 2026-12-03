finova-invoice-agent

Extract data from invoices and receipts with OCR, auto-categorize expenses, and flag anomalies such as duplicates and mismatched totals. Results are returned as clean, structured JSON.

This is an agent skill version of FINOVA. Your AI agent follows the instructions in SKILL.md and runs the bundled Python scripts on your machine.

What it does
Extracts vendor, invoice number, date, line items, taxes and totals from scanned or digital invoices and receipts.
Categorizes each expense using the category guide in references/expense-categories.md.
Flags anomalies using the rules in references/anomaly-rules.md, including duplicate invoices, total mismatches, unusual amounts and missing fields.
Returns structured JSON that follows references/output-schema.md.
Requirements

Processing runs locally on your machine.

Python [3.x, confirm version]
Python packages listed in scripts/requirements.txt
An OCR engine installed locally [for example Tesseract, confirm which one FINOVA uses]
Setup
bash
pip install -r scripts/requirements.txt

Then install your OCR engine using your operating system's package manager or the engine's official installer, and make sure it is available on your PATH.

Usage

Ask your agent something like:

Process the invoices in ./invoices, categorize the expenses and flag anything unusual.

The agent will run the scripts in order:

bash
python scripts/extract_invoice.py <input_file_or_folder>
python scripts/categorize_expenses.py <extracted_data.json>
python scripts/detect_anomalies.py <categorized_data.json>

See examples/ for a sample output and a sample session.

Package contents
finova-invoice-agent/
├── SKILL.md              Instructions your agent follows
├── README.md             This file
├── scripts/              Extraction, categorization and anomaly detection
├── references/           Categories, anomaly rules and output schema
└── examples/             Sample output and sample session (synthetic data)
Privacy

Documents are processed locally by the bundled scripts. [If you enable Agensi tools such as file-to-text parsing, the documents you pass to those tools are sent to them and charged to your Agensi credit. Review the Agensi terms at https://www.agensi.io/terms.]

Limitations
OCR accuracy depends on scan quality. Low-confidence fields are marked for review.
Categories and anomaly rules are general-purpose and may need adjusting for your business.
FINOVA is an assistive tool. Always review extracted figures and flagged items before relying on them for accounting, tax or compliance decisions.
Ownership and license

FINOVA is created and owned by Sounak Banerjee. This package is listed on Agensi under a non-exclusive license to display and deliver it through the platform.

Support

Questions or feedback: [add your contact email or GitHub link]