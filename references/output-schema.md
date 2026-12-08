# Output Schema

All scripts read and write JSON. Each step adds fields to the previous step's output.

## Step 1: `extracted_data.json` (extract_invoice.py)

```json
{
  "invoices": [
    {
      "source_file": "invoice1.pdf",
      "extraction_method": "pdf-text",
      "vendor": "Acme Cloud Services Ltd",
      "invoice_number": "INV-1001",
      "date": "2026-11-05",
      "currency": "USD",
      "line_items": [
        { "description": "Web hosting plan", "quantity": 2.0, "unit_price": 50.0, "amount": 100.0 }
      ],
      "subtotal": 115.0,
      "tax": 11.5,
      "total": 126.5,
      "needs_review": [],
      "confidence": 1.0
    }
  ]
}
```

| Field | Type | Notes |
|---|---|---|
| `source_file` | string | File name of the input document |
| `extraction_method` | string | `text`, `pdf-text` or `ocr` |
| `vendor`, `invoice_number` | string or null | `null` when not found |
| `date` | string or null | ISO format `YYYY-MM-DD` |
| `currency` | string or null | ISO code such as `USD`, `INR` |
| `line_items` | array | Each has `description`, `quantity`, `unit_price`, `amount` |
| `subtotal`, `tax`, `total` | number or null | Plain numbers, no currency symbols |
| `needs_review` | array | Fields that could not be read |
| `confidence` | number | 0 to 1, based on required fields found |
| `error` | string | Present only if a file failed to process |

## Step 2: `categorized_data.json` (categorize_expenses.py)

Adds to each invoice: `category`, `category_matched_on`, and a `category` on every line item.

## Step 3: `anomaly_report.json` (detect_anomalies.py)

```json
{
  "summary": {
    "invoices_checked": 9,
    "invoices_flagged": 3,
    "total_flags": 4,
    "by_severity": { "high": 2, "medium": 2, "low": 0 }
  },
  "flags": [
    {
      "source_file": "b.pdf",
      "invoice_number": "TR-5521",
      "code": "TOTAL_MISMATCH",
      "severity": "high",
      "message": "Total 300.0 does not match subtotal/items (220.0) + tax (22.0) = 242.0."
    }
  ],
  "invoices": []
}
```

`invoices` repeats the categorized invoice objects, so this one file holds the full result.

## Guidance for the agent

- Summarize results for the user in plain language and keep the JSON available as the machine-readable output.
- Always mention invoices with a non-empty `needs_review` list or low `confidence`.