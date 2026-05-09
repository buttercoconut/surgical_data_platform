"""
Business logic services.
"""
from typing import List
from .models import SurgicalDataPoint, SurgicalInstrument, SurgerySession

class DataProcessor:
    """Core logic for filtering, transforming, and analyzing data points."""

    def filter_by_instrument(self, data: List[SurgicalDataPoint], instrument_id: str) -> List[SurgicalDataPoint]:
        return [dp for dp in data if dp.instrument_id == instrument_id]

    def moving_average(self, data: List[SurgicalDataPoint], window: int = 5) -> List[float]:
        values = [dp.data_value for dp in data]
        if len(values) < window:
            return []
        ma = []
        for i in range(len(values) - window + 1):
            ma.append(sum(values[i:i+window]) / window)
        return ma

    def detect_anomaly(self, data: List[SurgicalDataPoint], threshold: float = 3.0) -> List[SurgicalDataPoint]:
        values = [dp.data_value for dp in data]
        mean = sum(values) / len(values)
        std = (sum((x - mean) ** 2 for x in values) / len(values)) ** 0.5
        return [dp for dp in data if abs(dp.data_value - mean) > threshold * std]
