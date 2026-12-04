"""Koordinatı bulunan mağazaları mağaza listesinden okur."""

from csv import DictReader
from pathlib import Path


def load_osm_stops() -> list[tuple[str, tuple[float, float]]]:
    """Mağaza adlarını ve (boylam, enlem) koordinatlarını dosya sırasıyla döndürür."""
    with Path(__file__).with_name("stores.csv").open(encoding="utf-8-sig", newline="") as stores:
        return [
            (row["magaza_adi"], (float(row["boylam"]), float(row["enlem"])))
            for row in DictReader(stores)
            if row.get("boylam") and row.get("enlem")
        ]
