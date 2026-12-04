"""Geoapify üzerinden yönlü sürüş mesafeleri ve rota geometrisi."""

import json
from math import isfinite
from typing import Sequence
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


Coordinate = tuple[float, float]  # Boylam, enlem.
_DRIVING = {"mode": "drive", "type": "short", "units": "metric"}


class GeoapifyError(RuntimeError):
    """Geoapify isteği veya yanıtı kullanılamadığında oluşur."""


class Geoapify:
    def __init__(self, api_key: str) -> None:
        self._api_key = api_key.strip()
        if not self._api_key:
            raise GeoapifyError("GEOAPIFY_API_KEY yerel olarak tanımlanmalı.")

    def driving_matrix(self, coordinates: Sequence[Coordinate]) -> list[list[float]]:
        size = len(coordinates)
        if size < 2 or size * size > 1000:
            raise ValueError("Matris 2 veya daha fazla durak ve en fazla 1.000 yönlü çift içermeli.")

        locations = [{"location": coordinate} for coordinate in coordinates]
        response = self._request(
            "routematrix", payload={**_DRIVING, "sources": locations, "targets": locations}
        )
        rows = response.get("sources_to_targets", [])
        if not isinstance(rows, list) or len(rows) != size or any(
            not isinstance(row, list) or len(row) != size for row in rows
        ):
            raise GeoapifyError("Geoapify beklenen boyutta sürüş matrisi döndürmedi.")

        matrix = []
        for start, row in enumerate(rows):
            distances = []
            for end, cell in enumerate(row):
                distance = cell.get("distance") if isinstance(cell, dict) else None
                if start == end:
                    distances.append(0.0)
                elif type(distance) in (int, float) and isfinite(distance) and distance >= 0:
                    distances.append(distance)
                else:
                    raise GeoapifyError(f"{start + 1}. duraktan {end + 1}. durağa sürüş mesafesi alınamadı.")
            matrix.append(distances)
        return matrix

    def driving_route(self, coordinates: Sequence[Coordinate]) -> dict:
        if len(coordinates) < 2:
            raise ValueError("Rota çizgisi için en az iki durak gerekli.")

        waypoints = "|".join(f"{latitude},{longitude}" for longitude, latitude in coordinates)
        response = self._request("routing", {**_DRIVING, "waypoints": waypoints, "format": "geojson"})
        features = response.get("features")
        if response.get("type") != "FeatureCollection" or not isinstance(features, list) or not features:
            raise GeoapifyError("Geoapify rota çizgisi döndürmedi.")

        route_features = []
        for feature in features:
            geometry = feature.get("geometry") if isinstance(feature, dict) else None
            if not isinstance(geometry, dict) or geometry.get("type") not in (
                "LineString", "MultiLineString"
            ) or not geometry.get("coordinates"):
                raise GeoapifyError("Geoapify rota çizgisi döndürmedi.")
            route_features.append({"type": "Feature", "geometry": geometry, "properties": {}})
        return {"type": "FeatureCollection", "features": route_features}

    def _request(self, endpoint: str, parameters: dict | None = None, payload: dict | None = None) -> dict:
        query = urlencode({**(parameters or {}), "apiKey": self._api_key})
        request = Request(
            f"https://api.geoapify.com/v1/{endpoint}?{query}",
            data=json.dumps(payload).encode("utf-8") if payload is not None else None,
            headers={"Accept": "application/json", "Content-Type": "application/json"},
        )
        try:
            with urlopen(request, timeout=30) as result:
                response = json.load(result)
        except HTTPError as error:
            raise GeoapifyError(f"Geoapify isteği başarısız oldu (HTTP {error.code}).") from None
        except (OSError, ValueError):
            raise GeoapifyError("Geoapify yanıtı alınamadı veya okunamadı.") from None
        if not isinstance(response, dict):
            raise GeoapifyError("Geoapify beklenen yanıt biçimini döndürmedi.")
        return response
