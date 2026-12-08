# Sample Session

A walkthrough of FINOVA Invoice Agent on five **synthetic** invoices. No real company or financial data is used. The full result is in `sample-invoice-output.json`.

## 1. The request

> **User:** Process the invoices in `./invoices`, categorize the expenses and flag anything unusual.

## 2. What the agent runs

```bash
python scripts/extract_invoice.py invoices -o extracted_data.json
python scripts/categorize_expenses.py extracted_data.json -o categorized_data.json
python scripts/detect_anomalies.py categorized_data.json -o anomaly_report.json
```

## 3. Script output

```text
Extracted 5 document(s) -> extracted_data.json
Categorized 5 invoice(s) -> categorized_data.json
  Software & Subscriptions: 2
  Office Supplies: 1
  Meals & Entertainment: 1
  Travel: 1
Checked 5 invoice(s): 2 flag(s) on 2 invoice(s) -> anomaly_report.json
  [HIGH] skyline_flight.txt: Total 300.0 does not match subtotal/items (220.0) + tax (22.0) = 242.0.
  [HIGH] acme_hosting_nov_copy.txt: Same vendor and invoice number as acme_hosting_nov.txt.
```

## 4. The agent's summary to the user

> I processed **5 invoices** and found **2 that need attention**.
>
> **High priority**
> - **skyline_flight.txt (Skyline Travel Co, TR-5521):** the total of 300.00 does not match the subtotal (220.00) plus tax (22.00), which comes to 242.00. Please check the invoice, since it may be an overcharge or a misread figure.
> - **acme_hosting_nov_copy.txt (Acme Cloud Services Ltd, INV-1001):** this has the same vendor and invoice number as `acme_hosting_nov.txt`. It looks like a duplicate, so avoid paying it twice.
>
> **Expense breakdown**
>
> | Category | Invoices | Total |
> |---|---|---|
> | Software & Subscriptions | 2 | 253.00 |
> | Travel | 1 | 300.00 |
> | Office Supplies | 1 | 110.00 |
> | Meals & Entertainment | 1 | 45.00 |
>
> All fields were read successfully on every invoice. The full results are in `anomaly_report.json`. Please review the flagged items before relying on these figures for accounting or tax purposes.

## What this shows

- Extraction, categorization and anomaly detection run in sequence.
- Flags come with a plain-language explanation and a suggested action.
- The agent explains results rather than accusing anyone: a flag is a reason to look, not proof of error.