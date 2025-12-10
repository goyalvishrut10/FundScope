import yfinance as yf
from typing import List, Tuple, Optional
from datetime import datetime
from requests import Session
from domain.interfaces import IDataRepository
from domain.models import Asset, MutualFund, DirectStock, Holding, AssetType
from infrastructure.cache_manager import JsonCacheManager
import yahooquery as yq
# --- 📚 THE MASTER CATALOG ---
# We map "Clean Names" to "Yahoo Tickers" directly.
# This bypasses the need to search Yahoo.
MASTER_CATALOG = {
    # --- Top Mutual Funds (Direct Growth) ---
    "Axis Bluechip Fund": "0P0000XW8F.BO",
    "HDFC Top 100 Fund": "0P0000XVTL.BO",
    "Parag Parikh Flexi Cap": "0P0000XW91.BO",
    "SBI Small Cap Fund": "0P0000XW1B.BO",
    "ICICI Prudential Bluechip": "0P0000XW4J.BO",
    "Nippon India Small Cap": "0P0000XW0O.BO",
    "Mirae Asset Large Cap": "0P0000XVU3.BO",
    "Kotak Emerging Equity": "0P0000XW64.BO",

    # --- Top Stocks (Nifty 50) ---
    "Reliance Industries": "RELIANCE.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "Infosys": "INFY.NS",
    "TCS": "TCS.NS",
    "ITC Limited": "ITC.NS",
    "Tata Motors": "TATAMOTORS.NS",
    "Larsen & Toubro": "LT.NS",
    "State Bank of India (SBI)": "SBIN.NS",
    "Bharti Airtel": "BHARTIARTL.NS",
    "Bajaj Finance": "BAJFINANCE.NS"
}


class CatalogDataRepository(IDataRepository):
    def __init__(self):
        self.cache = JsonCacheManager()
        self.session = yq.Ticker("AAPL", verify=False).session

    def search_asset(self, query: str) -> List[Tuple[str, str]]:
        """
        Search our local MASTER_CATALOG.
        Instant. Safe. No Network.
        """
        query = query.lower()
        results = []

        for name, ticker in MASTER_CATALOG.items():
            if query in name.lower():
                # Format: (Name, ID)
                results.append((name, ticker))

        return results

    def get_asset_details(self, asset_id: str) -> Optional[Asset]:
        """
        Fetches LIVE data using yfinance.
        """
        # 1. Check Cache
        cached = self.cache.get_asset(asset_id)
        if cached:
            return self._deserialize(cached)

        print(f"🌍 Fetching LIVE from yfinance: {asset_id}")
        try:
            ticker = yf.Ticker(asset_id, session=self.session)
            info = ticker.info

            # Identify Type
            q_type = info.get("quoteType", "MUTUALFUND")

            if q_type == "EQUITY":
                asset = self._fetch_stock(asset_id, info)
            else:
                asset = self._fetch_fund(asset_id, info)

            # 2. Save to Cache
            if asset:
                self.cache.save_asset(asset_id, self._serialize(asset))

            return asset

        except Exception as e:
            print(f"❌ Fetch Error: {e}")
            return None

    # --- FETCHERS ---
    def _fetch_stock(self, aid, info) -> DirectStock:
        return DirectStock(
            id=aid,
            name=info.get("shortName", aid),
            asset_type=AssetType.DIRECT_STOCK,
            last_updated=datetime.now().isoformat(),
            current_price=info.get("currentPrice", info.get("regularMarketPrice", 0.0)),
            sector=info.get("sector", "Unknown")
        )

    def _fetch_fund(self, aid, info) -> MutualFund:
        # Note: yfinance holdings are tricky.
        # For MVP, if yfinance fails to give holdings, we use a fallback or empty list.
        # This keeps the app from crashing.

        return MutualFund(
            id=aid,
            name=info.get("shortName", aid),
            asset_type=AssetType.MUTUAL_FUND,
            last_updated=datetime.now().isoformat(),
            current_price=info.get("regularMarketPrice", 0.0),
            holdings_list=[]  # yfinance often hides holdings behind paid walls, leaving empty for MVP safety
        )

    # --- SERIALIZATION ---
    def _serialize(self, asset: Asset) -> dict:
        data = {
            "id": asset.id,
            "name": asset.name,
            "type": asset.asset_type.name,
            "last_updated": asset.last_updated,
            "current_price": getattr(asset, "current_price", 0.0)
        }
        if isinstance(asset, MutualFund):
            data["holdings"] = [{"n": h.name, "t": h.ticker, "s": h.sector, "w": h.weight} for h in asset.holdings_list]
        return data

    def _deserialize(self, data: dict) -> Asset:
        t = AssetType[data["type"]]
        if t == AssetType.DIRECT_STOCK:
            return DirectStock(data["id"], data["name"], t, data["last_updated"], data["current_price"],
                               data.get("sector", "Unknown"))
        else:
            h_list = [Holding(h["n"], h["t"], h["s"], h["w"]) for h in data.get("holdings", [])]
            return MutualFund(data["id"], data["name"], t, data["last_updated"], data["current_price"], h_list)
