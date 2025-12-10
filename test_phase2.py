from infrastructure.repository import CatalogDataRepository

repo = CatalogDataRepository()

print("--- 🔍 TEST 1: CATALOG SEARCH ---")
# This checks our local list (Instant)
results = repo.search_asset("Reliance")
for name, pid in results:
    print(f"✅ Found: {name} | ID: {pid}")

print("\n--- 🌍 TEST 2: LIVE FETCH (yfinance) ---")
if results:
    first_id = results[0][1]
    asset = repo.get_asset_details(first_id)
    if asset:
        print(f"✅ Fetched Live: {asset.name}")
        print(f"   Price: ₹{asset.current_price}")