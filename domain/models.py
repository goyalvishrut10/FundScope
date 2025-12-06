"""
domain/models.py
----------------
This is the Source of Truth.
Defines strict data structures using Python Dataclasses.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional
from enum import Enum
from abc import ABC, abstractmethod


# --- 1. ENUMS (Strict Choices) ---
class AssetType(Enum):
    MUTUAL_FUND = "Mutual Fund"
    DIRECT_STOCK = "Direct Stock"
    ETF = "ETF"
    UNKNOWN = "Unknown"


class RiskLevel(Enum):
    LOW = "Low"
    MODERATE = "Moderate"
    HIGH = "High"
    VERY_HIGH = "Very High"
    UNKNOWN = "Unknown"


# --- 2. VALUE OBJECTS (Immutable) ---
@dataclass(frozen=True)
class Holding:
    """
    Represents a single 'Ingredient' inside a fund or portfolio.
    Frozen = You cannot change it after creation (Safety).
    """
    name: str
    ticker: Optional[str]  # None if it's a private company or cash
    sector: str
    weight: float  # Decimal: 0.05 means 5%

    @property
    def value_percentage(self) -> float:
        return self.weight * 100.0


# --- 3. ABSTRACT BASE CLASS (The Template) ---
@dataclass
class Asset(ABC):
    """
    The parent class. Both Funds and Stocks must look like this.
    """
    id: str  # Unique Identifier (ISIN or Yahoo Ticker)
    name: str
    asset_type: AssetType
    last_updated: str  # ISO Date String

    # Common behavior for all assets
    @abstractmethod
    def get_holdings(self) -> List[Holding]:
        """Every asset must be able to return a list of what's inside it."""
        pass


# --- 4. CONCRETE ENTITIES ---
@dataclass
class DirectStock(Asset):
    """
    A single stock. It holds 100% of itself.
    """
    current_price: float = 0.0  # Critical for converting Quantity -> Value
    sector: str = "Unknown"
    beta: float = 1.0

    def get_holdings(self) -> List[Holding]:
        # A stock is just one holding of itself (100% weight)
        return [
            Holding(
                name=self.name,
                ticker=self.id,
                sector=self.sector,
                weight=1.0
            )
        ]


@dataclass
class MutualFund(Asset):
    """
    A basket of stocks.
    """
    current_price: float = 0.0
    holdings_list: List[Holding] = field(default_factory=list)
    expense_ratio: float = 0.0
    category: str = "General"
    risk_level: RiskLevel = RiskLevel.UNKNOWN

    def get_holdings(self) -> List[Holding]:
        return self.holdings_list

    def get_sector_breakdown(self) -> Dict[str, float]:
        """Calculates sector weights strictly."""
        breakdown = {}
        for h in self.holdings_list:
            # We use .get() to handle new sectors safely
            current_val = breakdown.get(h.sector, 0.0)
            breakdown[h.sector] = current_val + h.weight
        return breakdown


# --- 5. THE HYBRID PORTFOLIO POSITION (Critical Logic) ---
@dataclass
class PortfolioPosition:
    """
    Links an Asset to the User.
    Handles the logic: Stocks use Quantity, Funds use Manual Value.
    """
    asset: Asset

    # Input Type A: For Stocks (Quantity)
    quantity: float = 0.0

    # Input Type B: For Funds (Total Value)
    manual_value: float = 0.0

    @property
    def current_value(self) -> float:
        """
        Calculates the True Rupee Value based on Asset Type.
        """
        # Case 1: Direct Stock -> Use Quantity * Live Price
        if self.asset.asset_type == AssetType.DIRECT_STOCK:
            if isinstance(self.asset, DirectStock):
                price = self.asset.current_price
                return self.quantity * price if price else 0.0
            return 0.0

        # Case 2: Mutual Fund -> Use Manual Input
        else:
            return self.manual_value

    def get_absolute_exposure(self) -> Dict[str, float]:
        """
        Returns exactly how many Rupees are in each stock.
        Example: {'HDFC Bank': 5000.0, 'ITC': 2000.0}
        """
        total_val = self.current_value
        exposure = {}
        holdings = self.asset.get_holdings()

        for h in holdings:
            # Formula: Total Investment in Fund * Weight of Stock
            rupee_val = total_val * h.weight
            exposure[h.name] = exposure.get(h.name, 0.0) + rupee_val

        return exposure
