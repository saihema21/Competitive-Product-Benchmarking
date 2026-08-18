import pandas as pd
import random

random.seed(42)

products = {
    "Our Product": {
        "price": 29,
        "rating": 4.2,
        "market_share": 12
    },
    "Competitor A": {
        "price": 39,
        "rating": 4.5,
        "market_share": 28
    },
    "Competitor B": {
        "price": 49,
        "rating": 4.4,
        "market_share": 24
    },
    "Competitor C": {
        "price": 25,
        "rating": 4.1,
        "market_share": 18
    },
    "Competitor D": {
        "price": 59,
        "rating": 4.6,
        "market_share": 10
    }
}

features = [
    ("Core Features", "Task Management"),
    ("Core Features", "Project Management"),
    ("Core Features", "Team Collaboration"),
    ("Analytics", "Advanced Analytics"),
    ("Analytics", "Custom Reports"),
    ("AI", "AI Assistant"),
    ("AI", "Predictive Insights"),
    ("AI", "AI Automation"),
    ("Integrations", "API Integration"),
    ("Integrations", "Third-Party Integrations"),
    ("Automation", "Workflow Automation"),
    ("Automation", "Smart Workflows"),
    ("Mobile", "Mobile Application"),
    ("Mobile", "Mobile Notifications"),
    ("Security", "Two-Factor Authentication"),
    ("Security", "Enterprise Security"),
    ("Security", "Data Encryption"),
    ("Customer Support", "24/7 Support"),
    ("Customer Support", "Live Chat Support"),
    ("Customer Support", "Dedicated Account Manager"),
    ("Customization", "Custom Dashboards"),
    ("Customization", "Custom Branding"),
    ("Reporting", "Executive Reports"),
    ("Reporting", "Performance Reports"),
    ("Collaboration", "Real-Time Collaboration"),
]

availability_levels = ["Yes", "Partial", "No"]

rows = []

benchmark_id = 1

for product_name, product_info in products.items():

    for category, feature in features:

        if product_name == "Our Product":
            availability = random.choices(
                availability_levels,
                weights=[60, 25, 15]
            )[0]
        else:
            availability = random.choices(
                availability_levels,
                weights=[70, 20, 10]
            )[0]

        competitor_names = [
            p for p in products.keys()
            if p != product_name
        ]

        competitor = random.choice(competitor_names)

        competitor_info = products[competitor]

        importance = random.randint(1, 5)
        demand = random.randint(1, 5)

        customer_rating = round(
            random.uniform(3.8, 4.7), 1
        )

        competitor_rating = competitor_info["rating"]

        ux_score = random.randint(60, 95)
        performance_score = random.randint(65, 96)
        integration_score = random.randint(55, 95)
        support_score = random.randint(60, 95)
        ai_score = random.randint(45, 95)
        security_score = random.randint(65, 98)

        if availability == "Yes":
            feature_score = importance
        elif availability == "Partial":
            feature_score = importance * 0.5
        else:
            feature_score = 0

        competitor_availability = random.choice(
            availability_levels
        )

        if competitor_availability == "Yes":
            competitor_feature_score = importance
        elif competitor_availability == "Partial":
            competitor_feature_score = importance * 0.5
        else:
            competitor_feature_score = 0

        feature_gap = max(
            0,
            competitor_feature_score - feature_score
        )

        competitive_advantage = max(
            0,
            feature_score - competitor_feature_score
        )

        opportunity_score = round(
            (demand * importance * 4)
            + (feature_gap * 10),
            2
        )

        if opportunity_score >= 70:
            priority = "High"
            action = "Prioritize in Roadmap"
        elif opportunity_score >= 40:
            priority = "Medium"
            action = "Evaluate for Next Release"
        elif opportunity_score >= 20:
            priority = "Low"
            action = "Monitor"
        else:
            priority = "Monitor"
            action = "No Immediate Action"

        rows.append({
            "Benchmark ID": benchmark_id,
            "Product Name": product_name,
            "Competitor Name": competitor,
            "Product Category": "SaaS Productivity",
            "Feature Category": category,
            "Feature Name": feature,
            "Our Product Availability":
                availability if product_name == "Our Product"
                else "N/A",
            "Competitor Availability":
                competitor_availability,
            "Feature Importance Score": importance,
            "Customer Demand Score": demand,
            "Customer Rating": customer_rating,
            "Competitor Rating": competitor_rating,
            "Our Product Price": products["Our Product"]["price"],
            "Competitor Price": competitor_info["price"],
            "Pricing Model": "Subscription",
            "User Experience Score": ux_score,
            "Performance Score": performance_score,
            "Integration Score": integration_score,
            "Customer Support Score": support_score,
            "Mobile App Availability":
                random.choice(["Yes", "No"]),
            "AI Capability Score": ai_score,
            "Security Score": security_score,
            "Market Share %":
                products[product_name]["market_share"],
            "Feature Gap Score": round(feature_gap, 2),
            "Competitive Advantage Score":
                round(competitive_advantage, 2),
            "Opportunity Score": opportunity_score,
            "Priority Level": priority,
            "Recommended Action": action
        })

        benchmark_id += 1


df = pd.DataFrame(rows)

df.to_csv(
    "data/benchmarking_data.csv",
    index=False
)

print("Dataset created successfully!")
print(f"Total records: {len(df)}")
print("File: data/benchmarking_data.csv")