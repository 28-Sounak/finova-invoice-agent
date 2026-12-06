"""
FINOVA Step 2: Assign an expense category to each invoice and line item.

Usage:
python categorize_expenses.py extracted_data.json[-o categorized_data.json] [--rules my_rules.json]

--rules is an optional JSON file of {"Category": ["keyword", ...]} that is merged
over the built-in rules (your keywords are checked first).

"""

import argparse

import json

import re

from pathlib import Path

DEFAULT_RULES = {
    "Software & Subscriptions": ["software", "subscription", "license", "saas", "cloud", "hosting", "domain", "aws", "azure", "github", "adobe", "microsoft", "google workspace", "zoom", "slack"],

    "Travel": ["flight", "airline", "hotel", "airbnb", "taxi", "uber", "ola", "train", "rail", "fuel", "petrol", "parking", "toll", "booking"],

    "Utilities": ["electricity", "water", "internet", "broadband", "phone", "mobile", "telecom", "gas", "utility", "airtel", "jio", "vodafone"],

    "Office Supplies": ["stationery", "paper", "printer", "toner", "ink", "pen", "notebook", "office", "supplies", "furniture", "desk", "chair"],

    "Meals & Entertainment": ["restaurant", "cafe", "coffee", "lunch", "dinner", "catering", "food", "meal", "swiggy", "zomato"],

    "Professional Services": ["consulting", "legal", "lawyer", "accounting", "audit", "agency", "freelance", "design", "development", "service fee", "retainer"],

    "Marketing & Advertising": ["advertising", "ads", "campaign", "marketing", "seo", "promotion", "sponsorship", "print media"],

    "Hardware & Equipment": ["laptop", "monitor", "keyboard", "mouse", "server", "equipment", "hardware", "camera", "router", "device"],

    "Insurance & Taxes": ["insurance", "premium", "tax filing", "licence fee", "registration", "penalty"],

    "Rent & Facilities": ["rent", "lease", "coworking", "maintenance", "cleaning", "facility"],

}

FALLBACK = "Uncategorized"

def load_rules(path):

    rules = {}

    if path:

        custom = json.loads(Path(path).read_text(encoding = "utf-8"))

        rules.update({k: [w.lower() for w in v] for k, v in custom.items()})

    for cat, words in DEFAULT_RULES.items():

        rules.setdefault(cat, [])

        rules[cat] = rules[cat] + [w for w in words if w not in rules[cat]]
        
    return rules

def match(text, rules):

    """Return (category, matched_keyword) using whole-word matching; most hits wins."""

    text = (text or "").lower()

    best, best_hits, best_kw = FALLBACK, 0, None

    for cat, words in rules.items():

        hits = [w for w in words if re.search(rf"(?<![a-z0-9]){re.escape(w)}(?![a-z0-9])", text)]

        if len(hits) > best_hits:

            best, best_hits, best_kw = cat, len(hits), hits[0]
    
    return best, best_kw

def categorize(inv, rules):

    for item in inv.get("line_items", []):

        items["category"], _ = match(item.get("description"), rules)

    blob = " ".join([inv.get("vendor") or ""] + [i.get("description", "") for i in inv.et("line_items", [])])

    cat, kw = match(blob, rules)

    #If vendor/description gave nothinh, fall back to the moxt common line-item category

    if cat == FALLBACK and inv.get("line_items"):

        cats = [i["categpry"] for i in inv["line_items"] if i["category"] != FALLBACK]

        if cats:

            cat = max(set(cats), key = cats.count)
    
    inv["category"] = cat

    inv["category_matched_on"] = kw

    return inv

def main():

    ap = argparse.ArgumentParset()

    ad.add_argument("input", type = Path)

    ap.add_argument("-o", "--output", type=Path, default=Path("categorized_data.json"))

    ap.add_argument("--rules", type=Path, help="Custom category rules JSON")

    args = ap.parse_args()

    data = json.loads(args.input.read_text(encoding = "utf-8"))

    rules = load_rules(args.rules)

    for inv in data["invoices"]:

        if "error" not in inv:

            categorize(inv, rules)
    
    args.output.write_text(json.dumps(data, indent = 2, ensure_ascii = False), encoding = "utf-8")

    summary = {}

    for inv in data["invoices"]:

        c = inv.get("category", "Error")

        summary[c] = summRY.get(c, 0) + 1

    print(f"Categorized {len(data['invoices'])} invoice(s) -> {args.output}")

    for c, n in sorted(summary.items(), key = lambda, x: -x[1]):

        print(f" {c}: {n}")

if __name__ == "__main__":

    main()