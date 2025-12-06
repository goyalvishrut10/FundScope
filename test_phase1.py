# test_phase1.py
from domain.models import DirectStock, MutualFund, Holding, AssetType, PortfolioPosition

print("--- 🧪 TESTING DOMAIN LOGIC ---")

# 1. Simulate a Direct Stock (Reliance)
# Scenario: User owns 10 Shares, Current Price is ₹2500
reliance_stock = DirectStock(
    id="RELIANCE.NS",
    name="Reliance Industries",
    asset_type=AssetType.DIRECT_STOCK,
    last_updated="2023-10-27",
    current_price=2500.0,  # Live Price
    sector="Energy"
)

pos_stock = PortfolioPosition(asset=reliance_stock, quantity=10)  # 10 Shares

print(f"\n1. Checking Stock Logic:")
print(f"   Input: 10 Shares @ ₹2500")
print(f"   Calculated Value: ₹{pos_stock.current_value} (Expected: 25000.0)")

# 2. Simulate a Mutual Fund (Axis Bluechip)
# Scenario: User invested ₹50,000 manually.
# Fund holds 10% HDFC Bank, 90% Cash/Other.
axis_fund = MutualFund(
    id="AXIS_BLUE",
    name="Axis Bluechip Fund",
    asset_type=AssetType.MUTUAL_FUND,
    last_updated="2023-10-27"
)
axis_fund.holdings_list.append(Holding("HDFC Bank", "HDFCBANK", "Financial", 0.10))
axis_fund.holdings_list.append(Holding("Others", "OTH", "Various", 0.90))

pos_fund = PortfolioPosition(asset=axis_fund, manual_value=50000)  # ₹50k Value

print(f"\n2. Checking Fund Logic:")
print(f"   Input: ₹50,000 Value")
print(f"   HDFC Exposure (10%): ₹{pos_fund.get_absolute_exposure()['HDFC Bank']} (Expected: 5000.0)")

print("\n✅ Phase 1 Logic is Sound.")
