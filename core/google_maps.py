"""Önceki Google Maps denemesinin istemcisi. Uygulama Geoapify kullanır."""

import json
from dataclasses import dataclass
from typing import Any, Sequence
from urllib.error import HTTPError
from urllib.request import Request, urlopen


_PLACES_URL = "https://places.googleapis.com/v1/places:searchText"
_ROUTES_URL = "https://routes.googleapis.com"
_MATRIX_BATCH = 25  # 50 konum ve 625 matris elemanı sınırına uyar.
_MAX_INTERMEDIATES = 25
_DRIVING = {"travelMode": "DRIVE", "routingPreference": "TRAFFIC_UNAWARE"}


class GoogleMapsError(RuntimeError):
    """Google Maps isteği veya sonucu kullanılamadığında oluşur."""


@dataclass(frozen=True)
class Place:
    place_id: str
    name: str
    address: str
    latitude: float
    longitude: float


class GoogleMaps:
    def __init__(self, api_key: str) -> None:
        self._api_key = api_key.strip()
        if not self._api_key:
            raise ValueError("Google Maps API anahtarı gerekli.")

    def find_places(self, name: str, address: str) -> list[Place]:
        """Ad ve adrese göre doğrulama için en fazla üç açık işletme adayı döndürür."""
        response = self._post(
            _PLACES_URL,
            {
                "textQuery": f"{name}, {address}",
                "languageCode": "tr",
                "regionCode": "TR",
                "pageSize": 3,
            },
            "places.id,places.displayName,places.formattedAddress,"
            "places.location,places.businessStatus",
        )
        return [
            Place(
                item["id"],
                item["displayName"]["text"],
                item["formattedAddress"],
                item["location"]["latitude"],
                item["location"]["longitude"],
            )
            for item in response.get("places", [])
            if item.get("businessStatus") == "OPERATIONAL"
        ]

    def driving_matrix(self, place_ids: Sequence[str]) -> list[list[int]]:
        """Verilen yer sırasına göre yönlü sürüş mesafelerini metre olarak döndürür."""
        size = len(place_ids)
        if size < 2 or len(set(place_ids)) != size:
            raise ValueError("Mesafe matrisi için en az iki farklı yer kimliği gerekli.")

        waypoints = [{"waypoint": {"placeId": place_id}} for place_id in place_ids]
        batches = range(0, size, _MATRIX_BATCH)
        matrix = [[0] * size for _ in place_ids]
        for first_row in batches:
            origins = waypoints[first_row:first_row + _MATRIX_BATCH]
            for first_column in batches:
                destinations = waypoints[first_column:first_column + _MATRIX_BATCH]
                elements = self._post(
                    f"{_ROUTES_URL}/distanceMatrix/v2:computeRouteMatrix",
                    {**_DRIVING, "origins": origins, "destinations": destinations},
                    "originIndex,destinationIndex,status,condition,distanceMeters",
                )
                # Google, sıfır değerli indeksleri ve mesafeleri yanıttan çıkarabilir.
                distances = {
                    (item.get("originIndex", 0), item.get("destinationIndex", 0)): item.get(
                        "distanceMeters", 0
                    )
                    for item in elements
                    if item.get("condition") == "ROUTE_EXISTS"
                    and item.get("status", {}).get("code", 0) == 0
                }
                for row in range(len(origins)):
                    for column in range(len(destinations)):
                        start, end = first_row + row, first_column + column
                        if start == end:
                            continue
                        if (row, column) not in distances:
                            raise GoogleMapsError(
                                f"{start + 1}. duraktan {end + 1}. durağa sürüş mesafesi alınamadı."
                            )
                        matrix[start][end] = distances[row, column]
        return matrix

    def driving_line(self, ordered_place_ids: Sequence[str]) -> list[list[float]]:
        """Ziyaret sırasındaki rota çizgisini [boylam, enlem] noktalarıyla döndürür."""
        if len(ordered_place_ids) < 2:
            raise ValueError("Rota çizgisi için en az iki yer kimliği gerekli.")

        waypoints = [{"placeId": place_id} for place_id in ordered_place_ids]
        line: list[list[float]] = []
        # Bir isteğin son durağı sonraki isteğin başlangıcıdır.
        segment_size = _MAX_INTERMEDIATES + 2
        for offset in range(0, len(waypoints) - 1, segment_size - 1):
            segment = waypoints[offset:offset + segment_size]
            response = self._post(
                f"{_ROUTES_URL}/directions/v2:computeRoutes",
                {
                    **_DRIVING,
                    "origin": segment[0],
                    "destination": segment[-1],
                    "intermediates": segment[1:-1],
                    "polylineEncoding": "GEO_JSON_LINESTRING",
                },
                "routes.polyline.geoJsonLinestring",
            )
            route = next(iter(response.get("routes", [])), {})
            geometry = route.get("polyline", {}).get("geoJsonLinestring", {})
            points = geometry.get("coordinates", [])
            if len(points) < 2:
                raise GoogleMapsError("Google Maps rota çizgisi döndürmedi.")
            line.extend(points[1:] if line and line[-1] == points[0] else points)
        return line

    def _post(self, url: str, payload: dict, fields: str) -> Any:
        request = Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "X-Goog-Api-Key": self._api_key,
                "X-Goog-FieldMask": fields,
            },
        )
        try:
            with urlopen(request, timeout=30) as response:
                return json.load(response)
        except HTTPError as error:
            raise GoogleMapsError(f"Google Maps isteği başarısız oldu (HTTP {error.code}).") from error
        except (OSError, ValueError) as error:
            raise GoogleMapsError("Google Maps yanıtı alınamadı veya okunamadı.") from error
