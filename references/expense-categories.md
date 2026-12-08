# Expense Categories

`scripts/categorize_expenses.py` assigns every invoice and line item one of the categories below by matching whole-word keywords against the vendor name and item descriptions. The category with the most keyword hits wins. If nothing matches, the result is `Uncategorized`.

| Category | Typical keywords | Examples |
|---|---|---|
| Software & Subscriptions | software, subscription, license, saas, cloud, hosting, domain, github, adobe, zoom, slack | Web hosting, SaaS plan, domain renewal |
| Travel | flight, airline, hotel, airbnb, taxi, uber, train, fuel, parking, toll | Flight tickets, hotel stay, cab fare |
| Utilities | electricity, water, internet, broadband, phone, mobile, telecom, gas | Broadband bill, mobile recharge |
| Office Supplies | stationery, paper, printer, toner, ink, notebook, supplies, furniture, desk, chair | Printer paper, desk chair |
| Meals & Entertainment | restaurant, cafe, coffee, lunch, dinner, catering, food, meal | Team lunch, client dinner |
| Professional Services | consulting, legal, accounting, audit, agency, freelance, design, development, retainer | Legal fees, freelance design |
| Marketing & Advertising | advertising, ads, campaign, marketing, seo, promotion, sponsorship | Ad campaign, SEO retainer |
| Hardware & Equipment | laptop, monitor, keyboard, mouse, server, equipment, hardware, camera, router | Laptop, monitor |
| Insurance & Taxes | insurance, premium, tax filing, registration, penalty | Insurance premium |
| Rent & Facilities | rent, lease, coworking, maintenance, cleaning, facility | Coworking fee, office rent |
| Uncategorized | (no match) | Needs manual review |

## Customizing

Create a JSON file mapping category names to keywords and pass it with `--rules`:

```json
{
  "Software & Subscriptions": ["notion", "figma"],
  "Client Gifts": ["gift", "hamper"]
}
```

Custom keywords are checked first and are merged with the defaults. New category names are allowed.

## Guidance for the agent

- Report categories exactly as named above, unless the user supplied custom rules.
- Treat `Uncategorized` as a prompt to ask the user, not as an error.
- `category_matched_on` in the output shows which keyword triggered the category, which is useful when explaining a result.