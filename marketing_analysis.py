"""Marketing Campaign Analysis.

Figures are rounded values read from the Power BI dashboard (Quarter = Qtr2).
"""

REVENUE_BY_REGION_BN = {
    "Pan India": 0.14,
    "West India": 0.11,
    "North India": 0.08,
    "East India": 0.07,
    "South India": 0.07,
}

ROAS_BY_CHANNEL = {"LinkedIn": 27, "Google Ads": 23}

IMPRESSIONS = 58_000_000
CLICKS = 2_000_000
ENROLLMENTS = 81_761


def percentage(part, whole):
    return part / whole * 100


def main():
    print("=== Marketing Campaign Analysis (Qtr2) ===")

    total = sum(REVENUE_BY_REGION_BN.values())
    print("\nRevenue by region:")
    for region, revenue in REVENUE_BY_REGION_BN.items():
        share = percentage(revenue, total)
        print(f"  {region:<12} {revenue:.2f} bn  ({share:.1f}%)")

    best_region = max(REVENUE_BY_REGION_BN, key=REVENUE_BY_REGION_BN.get)
    best_channel = max(ROAS_BY_CHANNEL, key=ROAS_BY_CHANNEL.get)
    print(f"\nTop region: {best_region}")
    print(f"Best channel by ROAS: {best_channel} ({ROAS_BY_CHANNEL[best_channel]})")

    print("\nCampaign funnel:")
    print(f"  Click-through rate: {percentage(CLICKS, IMPRESSIONS):.2f}%")
    print(f"  Click to enrollment: {percentage(ENROLLMENTS, CLICKS):.2f}%")


if __name__ == "__main__":
    main()
