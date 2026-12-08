# Anomaly Rules

`scripts/detect_anomalies.py` runs the checks below. Each flag has a code, a severity (`high`, `medium`, `low`) and a plain-language message. Flags are sorted by severity.

| Code | Severity | Triggered when | Suggested action |
|---|---|---|---|
| `MISSING_FIELD` | high for `total` and `vendor`, otherwise medium | A required field could not be read (vendor, invoice number, date, total, line items) | Check the source document, possibly a low-quality scan |
| `TOTAL_MISMATCH` | high | Total differs from subtotal (or line-item sum) plus tax by more than the tolerance | Verify the invoice arithmetic and the extracted figures |
| `SUBTOTAL_MISMATCH` | medium | Line items do not add up to the stated subtotal | Check for missed or misread line items |
| `NON_POSITIVE_TOTAL` | high | Total is zero or negative | Confirm whether it is a credit note or an extraction error |
| `FUTURE_DATE` | medium | Invoice date is later than today | Check date format (day/month vs month/day) |
| `DUPLICATE_INVOICE` | high | Same vendor and invoice number appear more than once | Do not pay twice; confirm which copy is genuine |
| `POSSIBLE_DUPLICATE` | medium | Same vendor, date and total, but different or missing invoice number | Compare the documents |
| `UNUSUAL_AMOUNT` | medium | Total is a statistical outlier within its category | Confirm the amount is intended |

## Parameters

- **Tolerance:** default 2% of the total (`--tolerance 0.02`), with a minimum of 0.01 to absorb rounding.
- **Outlier test:** needs at least 4 invoices in the same category. A total is flagged when it is above Q3 + 1.5 × IQR and more than twice the category median.
- **Duplicates:** vendor names are compared case-insensitively.

## Guidance for the agent

- Present high-severity flags first and explain each in plain language.
- A flag is a reason to look, not proof of error or fraud. Never accuse a vendor or person.
- Dates like `12/11/2026` are read as day/month. Mention this if a `FUTURE_DATE` flag looks wrong.