"""Demo data for Agthia E-commerce Hub tools.

All numbers are fictional — for demonstration purposes only.
Brands are real Agthia portfolio brands; platform metrics are illustrative.
"""

PLATFORMS = ["Amazon.ae", "Noon", "Talabat", "Careem", "Instashop", "Kibsons"]

BRANDS = [
    {"name": "Al Ain Water", "bu": "Water & Food", "category": "Water"},
    {"name": "VOSS", "bu": "Water & Food", "category": "Water"},
    {"name": "Al Foah", "bu": "Snacking", "category": "Dates"},
    {"name": "Grand Mills", "bu": "Agri-Business", "category": "Flour & Pantry"},
    {"name": "Nabil", "bu": "Protein & Frozen", "category": "Processed Meat"},
    {"name": "Abu Auf", "bu": "Snacking", "category": "Snacks & Coffee"},
]

# ── Cross-Platform Scorecard demo data ──────────────────────────────────
# brand → platform → metrics
SCORECARD_DATA = {
    "Al Ain Water": {
        "Amazon.ae": {"gmv_aed": 820000, "units": 95000, "conversion": 8.2, "ad_roas": 4.1, "return_rate": 1.2, "sla_compliance": 97, "content_score": 78},
        "Noon":      {"gmv_aed": 640000, "units": 74000, "conversion": 6.8, "ad_roas": 3.2, "return_rate": 1.8, "sla_compliance": 92, "content_score": 65},
        "Talabat":   {"gmv_aed": 310000, "units": 42000, "conversion": 11.5, "ad_roas": 0, "return_rate": 0.5, "sla_compliance": 88, "content_score": 55},
        "Careem":    {"gmv_aed": 180000, "units": 25000, "conversion": 9.1, "ad_roas": 0, "return_rate": 0.8, "sla_compliance": 85, "content_score": 50},
    },
    "VOSS": {
        "Amazon.ae": {"gmv_aed": 420000, "units": 18000, "conversion": 5.5, "ad_roas": 3.8, "return_rate": 2.1, "sla_compliance": 95, "content_score": 82},
        "Noon":      {"gmv_aed": 210000, "units": 9500,  "conversion": 4.2, "ad_roas": 2.9, "return_rate": 2.5, "sla_compliance": 90, "content_score": 70},
        "Instashop": {"gmv_aed": 85000,  "units": 3800,  "conversion": 7.0, "ad_roas": 0, "return_rate": 1.0, "sla_compliance": 82, "content_score": 45},
    },
    "Al Foah": {
        "Amazon.ae": {"gmv_aed": 550000, "units": 32000, "conversion": 7.4, "ad_roas": 5.2, "return_rate": 0.9, "sla_compliance": 96, "content_score": 85},
        "Noon":      {"gmv_aed": 380000, "units": 22000, "conversion": 6.1, "ad_roas": 4.0, "return_rate": 1.4, "sla_compliance": 91, "content_score": 72},
        "Talabat":   {"gmv_aed": 120000, "units": 8000,  "conversion": 10.2, "ad_roas": 0, "return_rate": 0.6, "sla_compliance": 87, "content_score": 58},
        "Kibsons":   {"gmv_aed": 95000,  "units": 6500,  "conversion": 12.0, "ad_roas": 0, "return_rate": 0.3, "sla_compliance": 94, "content_score": 60},
    },
    "Grand Mills": {
        "Amazon.ae": {"gmv_aed": 290000, "units": 28000, "conversion": 6.0, "ad_roas": 3.0, "return_rate": 0.7, "sla_compliance": 93, "content_score": 62},
        "Noon":      {"gmv_aed": 185000, "units": 18000, "conversion": 5.2, "ad_roas": 2.5, "return_rate": 1.1, "sla_compliance": 88, "content_score": 55},
        "Careem":    {"gmv_aed": 72000,  "units": 7500,  "conversion": 8.8, "ad_roas": 0, "return_rate": 0.4, "sla_compliance": 80, "content_score": 40},
    },
    "Nabil": {
        "Amazon.ae": {"gmv_aed": 180000, "units": 12000, "conversion": 4.8, "ad_roas": 2.8, "return_rate": 3.2, "sla_compliance": 89, "content_score": 58},
        "Noon":      {"gmv_aed": 140000, "units": 9500,  "conversion": 4.0, "ad_roas": 2.1, "return_rate": 3.8, "sla_compliance": 84, "content_score": 48},
        "Talabat":   {"gmv_aed": 250000, "units": 18000, "conversion": 13.5, "ad_roas": 0, "return_rate": 1.5, "sla_compliance": 91, "content_score": 52},
    },
    "Abu Auf": {
        "Amazon.ae": {"gmv_aed": 165000, "units": 14000, "conversion": 6.5, "ad_roas": 3.5, "return_rate": 1.0, "sla_compliance": 94, "content_score": 75},
        "Noon":      {"gmv_aed": 110000, "units": 9000,  "conversion": 5.0, "ad_roas": 2.8, "return_rate": 1.5, "sla_compliance": 89, "content_score": 68},
    },
}

# ── JBP demo data ───────────────────────────────────────────────────────
JBP_PERIODS = ["Q1 2025", "Q2 2025", "Q3 2025", "Q4 2025"]

JBP_TARGETS = {
    ("Al Ain Water", "Amazon.ae"): {"gmv_target": 900000, "ad_spend": 45000, "new_skus": 3, "content_refresh": True},
    ("Al Ain Water", "Noon"):      {"gmv_target": 700000, "ad_spend": 35000, "new_skus": 2, "content_refresh": True},
    ("Al Foah", "Amazon.ae"):      {"gmv_target": 600000, "ad_spend": 30000, "new_skus": 4, "content_refresh": False},
    ("Al Foah", "Noon"):           {"gmv_target": 420000, "ad_spend": 22000, "new_skus": 2, "content_refresh": True},
    ("Grand Mills", "Amazon.ae"):  {"gmv_target": 350000, "ad_spend": 18000, "new_skus": 2, "content_refresh": True},
    ("Nabil", "Talabat"):          {"gmv_target": 300000, "ad_spend": 0,     "new_skus": 5, "content_refresh": True},
    ("VOSS", "Amazon.ae"):         {"gmv_target": 500000, "ad_spend": 25000, "new_skus": 1, "content_refresh": False},
}

COMMERCIAL_CALENDAR = [
    {"event": "Ramadan",           "start": "2025-02-28", "end": "2025-03-30", "platforms": ["Amazon.ae", "Noon", "Talabat", "Careem", "Instashop", "Kibsons"]},
    {"event": "Eid Al-Fitr",       "start": "2025-03-30", "end": "2025-04-05", "platforms": ["Amazon.ae", "Noon", "Talabat", "Careem", "Instashop"]},
    {"event": "Amazon Prime Day",  "start": "2025-07-15", "end": "2025-07-16", "platforms": ["Amazon.ae"]},
    {"event": "Back to School",    "start": "2025-08-20", "end": "2025-09-10", "platforms": ["Amazon.ae", "Noon"]},
    {"event": "White Friday",      "start": "2025-11-21", "end": "2025-11-30", "platforms": ["Amazon.ae", "Noon"]},
    {"event": "UAE National Day",  "start": "2025-12-01", "end": "2025-12-03", "platforms": ["Amazon.ae", "Noon", "Talabat", "Careem"]},
    {"event": "Year-End Sale",     "start": "2025-12-15", "end": "2025-12-31", "platforms": ["Amazon.ae", "Noon"]},
]

PAST_QBR_ACTIONS = {
    ("Al Ain Water", "Amazon.ae"): [
        {"action": "Launch A+ Content for top 5 ASINs", "owner": "Brand Team", "status": "done"},
        {"action": "Increase Sponsored Products budget by 20%", "owner": "Hub", "status": "done"},
        {"action": "Resolve FBA inbound delays (avg 5 days)", "owner": "Hub", "status": "open"},
        {"action": "Negotiate co-funded deal page for Ramadan", "owner": "Hub", "status": "open"},
    ],
    ("Al Foah", "Amazon.ae"): [
        {"action": "Refresh hero images for date gift boxes", "owner": "Brand Team", "status": "done"},
        {"action": "Fix pricing discrepancy on 1kg SKU", "owner": "Hub", "status": "open"},
        {"action": "Submit Vine reviews for 3 new SKUs", "owner": "Brand Team", "status": "open"},
    ],
    ("Grand Mills", "Amazon.ae"): [
        {"action": "Add flour 2kg and 5kg to FBA", "owner": "Hub", "status": "open"},
        {"action": "Create brand store page", "owner": "Brand Team", "status": "open"},
    ],
}

# ── Platform Evaluation demo data ───────────────────────────────────────
EVAL_CRITERIA = [
    {"criterion": "Strategic Fit", "weight": 20, "description": "Alignment with group digital strategy and target consumer segments"},
    {"criterion": "Margin Impact", "weight": 18, "description": "Net margin after commissions, fees, logistics, and trade spend"},
    {"criterion": "Audience Reach", "weight": 15, "description": "Platform MAU, category traffic, overlap with Agthia target demographics"},
    {"criterion": "Operational Complexity", "weight": 15, "description": "Integration effort, fulfillment model, catalog onboarding, ongoing ops"},
    {"criterion": "Cannibalization Risk", "weight": 12, "description": "Risk of shifting existing channel revenue vs. incremental growth"},
    {"criterion": "Data & Analytics Access", "weight": 10, "description": "Quality of sales data, audience insights, ad reporting from the platform"},
    {"criterion": "Scalability", "weight": 5, "description": "Ability to scale across BUs and categories once pilot succeeds"},
    {"criterion": "Innovation Potential", "weight": 5, "description": "Beta tools, retail media, AI features, co-marketing programs"},
]

PLATFORM_PROFILES = {
    "Kibsons (E-grocery)": {
        "type": "E-grocery",
        "commission": "15-20%",
        "min_assortment": "10 SKUs",
        "fulfillment": "Platform warehouse",
        "audience": "Premium expat households, health-conscious",
        "data_access": "Basic sales reports, no ad platform",
        "notes": "Strong in fresh & premium; growing pantry category; good for VOSS, Al Ain premium packs",
    },
    "Noon Retail Media": {
        "type": "Retail Media (existing platform)",
        "commission": "N/A (media spend)",
        "min_assortment": "Already listed",
        "fulfillment": "Existing Noon fulfillment",
        "audience": "Noon shoppers — high intent, UAE/KSA",
        "data_access": "Campaign analytics, ROAS, impression share",
        "notes": "Sponsored products + display ads; comparable to Amazon Ads; growing adoption in FMCG",
    },
    "Amazon Fresh UAE": {
        "type": "Q-commerce / E-grocery",
        "commission": "12-18%",
        "min_assortment": "20 SKUs",
        "fulfillment": "Amazon Fresh FC",
        "audience": "Amazon Prime members, grocery shoppers",
        "data_access": "Full Amazon analytics suite",
        "notes": "High basket size; complements regular Amazon.ae; requires cold chain for some SKUs",
    },
    "YallaMarket": {
        "type": "Q-commerce",
        "commission": "20-25%",
        "min_assortment": "15 SKUs",
        "fulfillment": "Dark stores",
        "audience": "Young urban, impulse/convenience shoppers",
        "data_access": "Limited — basic sales data",
        "notes": "Growing but smaller player; 15-min delivery; good for water, snacks, impulse categories",
    },
    "Deliveroo (Grocery)": {
        "type": "Q-commerce",
        "commission": "18-25%",
        "min_assortment": "10 SKUs",
        "fulfillment": "Partner dark stores / retail",
        "audience": "Food delivery users expanding to grocery",
        "data_access": "Basic order data",
        "notes": "Strong brand but grocery is secondary to restaurant; testing FMCG partnerships",
    },
}
