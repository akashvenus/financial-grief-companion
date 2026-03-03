PERSONAS = {
    "maria": {
        "id": "maria",
        "name": "Maria Santos",
        "age": 43,
        "province": "Ontario",
        "crisis_type": "Divorce",
        "monthly_income": 2900,
        "monthly_expenses": 4100,
        "household_size": 3,
        "has_children": True,
        "employment": "part_time",
        "debts": [
            {"id": "d1", "creditor": "TD Bank",      "type": "credit_card", "amount": 9200,   "months_behind": 3, "apr": None},
            {"id": "d2", "creditor": "RBC",           "type": "credit_card", "amount": 4400,   "months_behind": 1, "apr": None},
            {"id": "d3", "creditor": "CIBC Mortgage", "type": "mortgage",    "amount": 312000, "months_behind": 2, "apr": None},
        ],
        "legal_notices": [
            {"type": "collections_letter",      "creditor": "TD Bank",   "days_until_deadline": 12},
            {"type": "utility_shutoff_warning", "creditor": "Hydro One", "days_until_deadline": 6},
        ],
        "assets": {"home_value": 680000, "car_value": 9000, "savings": 380, "rrsp": 14000},
        "benefits_received": [],
        "notes": "Recently divorced. Husband managed all finances. Has not filed 2023 taxes — blocking Canada Child Benefit access."
    },
    "james": {
        "id": "james",
        "name": "James Okafor",
        "age": 51,
        "province": "Alberta",
        "crisis_type": "Job Loss",
        "monthly_income": 1800,
        "monthly_expenses": 3300,
        "household_size": 2,
        "has_children": False,
        "employment": "unemployed",
        "debts": [
            {"id": "d1", "creditor": "Alberta Health Services", "type": "medical",     "amount": 8400, "months_behind": 5, "apr": None},
            {"id": "d2", "creditor": "Scotiabank",              "type": "credit_card", "amount": 6900, "months_behind": 4, "apr": None},
            {"id": "d3", "creditor": "Money Mart",              "type": "payday_loan", "amount": 1500, "months_behind": 1, "apr": 365},
        ],
        "legal_notices": [
            {"type": "eviction_notice",         "creditor": "Mainstreet Equity", "days_until_deadline": 5},
            {"type": "wage_garnishment_threat", "creditor": "Scotiabank",        "days_until_deadline": 11},
        ],
        "assets": {"home_value": 0, "car_value": 5500, "savings": 120, "rrsp": 0},
        "benefits_received": ["employment_insurance"],
        "notes": "Laid off 7 months ago. EI expiring in 6 weeks. Money Mart payday loan at 365% APR is compounding the crisis."
    },
    "priya": {
        "id": "priya",
        "name": "Priya Nair",
        "age": 38,
        "province": "British Columbia",
        "crisis_type": "Business Collapse",
        "monthly_income": 0,
        "monthly_expenses": 4600,
        "household_size": 1,
        "has_children": False,
        "employment": "self_employed_dissolved",
        "debts": [
            {"id": "d1", "creditor": "BDC",         "type": "business_loan",  "amount": 78000, "months_behind": 4, "apr": None},
            {"id": "d2", "creditor": "Amex Canada", "type": "credit_card",    "amount": 19000, "months_behind": 4, "apr": None},
            {"id": "d3", "creditor": "TD Personal", "type": "credit_card",    "amount": 8700,  "months_behind": 2, "apr": None},
            {"id": "d4", "creditor": "Vancity",     "type": "line_of_credit", "amount": 22000, "months_behind": 3, "apr": None},
        ],
        "legal_notices": [
            {"type": "collections_lawsuit", "creditor": "Amex Canada", "days_until_deadline": 10},
        ],
        "assets": {"home_value": 0, "car_value": 0, "savings": 950, "rrsp": 31000, "tfsa": 4200},
        "benefits_received": [],
        "notes": "Vancouver restaurant closed after rent increases. Personal guarantor on BDC loan. May qualify for self-employed EI special benefits but hasn't applied."
    }
}

CANADIAN_REFERENCE = {
    # Lending thresholds — Criminal Code s.347, amended Jan 1 2025
    "criminal_interest_rate_apr": 35,
    "payday_loan_cap_per_100": 14,

    # Statute of limitations by province (years from last payment)
    "statute_of_limitations": {
        "Ontario":                      2,
        "British Columbia":             2,
        "Alberta":                      2,
        "Quebec":                       3,
        "Saskatchewan":                 2,
        "Manitoba":                     2,
        "Nova Scotia":                  2,
        "New Brunswick":                2,
        "Newfoundland and Labrador":    6,
        "Prince Edward Island":         6,
    },

    # Document generation context — Canadian laws only
    "collection_laws_by_province": {
        "Ontario":          "Collection and Debt Settlement Services Act (CDSSA)",
        "British Columbia": "Business Practices and Consumer Protection Act (BPCPA)",
        "Alberta":          "Fair Trading Act (FTA)",
        "Quebec":           "Consumer Protection Act (CPA)",
        "Saskatchewan":     "Consumer Protection and Business Practices Act",
        "Manitoba":         "Consumer Protection Act",
        "Nova Scotia":      "Collection Agencies Act",
        "New Brunswick":    "Collection Agencies Act",
    },

    # Safer alternatives to predatory lenders
    "safer_alternatives": [
        "Credit Counselling Canada — creditcounsellingcanada.ca or 1-866-398-5999",
        "Licensed Insolvency Trustee (LIT) free consult — canada.ca/find-lit or 1-877-376-9902",
        "211 Canada — call 2-1-1 for local emergency financial assistance",
        "Financial Consumer Agency of Canada — canada.ca/fcac or 1-866-461-3222",
    ]
}