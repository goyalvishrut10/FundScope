"""
domain/interfaces.py
--------------------
The Contract.
Infrastructure layers (Yahoo/AMFI) must obey these rules.
"""

from abc import ABC, abstractmethod
from typing import List, Optional, Tuple
from domain.models import Asset


class IDataRepository(ABC):
    """
    Abstract Base Class for Data Fetching.
    """

    @abstractmethod
    def search_asset(self, query: str) -> List[Tuple[str, str]]:
        """
        Input: "HDFC"
        Output: [("HDFC Top 100", "ID_123"), ("HDFC Bank", "ID_456")]
        """
        pass

    @abstractmethod
    def get_asset_details(self, asset_id: str) -> Optional[Asset]:
        """
        Fetches full details (Holdings, Price, Sector).
        Returns None if fetch fails (Graceful Degradation).
        """
        pass
