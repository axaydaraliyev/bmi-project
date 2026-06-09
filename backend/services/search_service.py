import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from models import BTS

M39_ROUTE = [
    [41.2995, 69.2401],
    [40.9983, 68.7890],
    [40.7971, 68.6617],
    [40.4897, 68.7842],
    [40.1250, 67.8800],
    [39.9300, 67.1800],
    [39.6542, 66.9597],
]

M39_BOUNDS = [[39.55, 66.75], [41.4, 69.45]]

SEARCH_ITEMS = [
    {
        "type": "route",
        "title": "M-39 magistrali",
        "description": "Toshkent - Sirdaryo - Jizzax - Samarqand yo'nalishi",
        "center": [40.45, 68.05],
        "bounds": M39_BOUNDS,
        "route": M39_ROUTE,
        "keywords": ["m39", "m-39", "m 39", "magistral", "m39 magistral", "m-39 magistrali"],
    },
    {
        "type": "place",
        "title": "Toshkent M-39 boshlanish nuqtasi",
        "description": "M-39 yo'nalishining Toshkent tomoni",
        "center": [41.2995, 69.2401],
        "keywords": ["toshkent", "tashkent", "toshkent m39"],
    },
    {
        "type": "place",
        "title": "Sirdaryo M-39 qismi",
        "description": "M-39 yo'nalishining Sirdaryo hududi",
        "center": [40.7971, 68.6617],
        "keywords": ["sirdaryo", "syrdarya", "sirdaryo m39"],
    },
    {
        "type": "place",
        "title": "Jizzax M-39 qismi",
        "description": "M-39 yo'nalishining Jizzax hududi",
        "center": [40.1250, 67.8800],
        "keywords": ["jizzax", "jizzakh", "jizzax m39"],
    },
    {
        "type": "place",
        "title": "Samarqand M-39 yakuniy nuqtasi",
        "description": "M-39 yo'nalishining Samarqand tomoni",
        "center": [39.6542, 66.9597],
        "keywords": ["samarqand", "samarkand", "samarqand m39"],
    },
]


def normalize(value):
    return value.lower().replace("-", "").replace(" ", "")


def item_matches(query, item):
    normalized_query = normalize(query)
    searchable = [item["title"], item["description"], *item.get("keywords", [])]
    return any(normalized_query in normalize(value) for value in searchable)


def search_real_map(query):
    params = {
        "q": query.strip(),
        "format": "jsonv2",
        "limit": 6,
        "addressdetails": 1,
        "countrycodes": "uz",
        "accept-language": "uz",
    }
    url = f"https://nominatim.openstreetmap.org/search?{urlencode(params)}"
    request = Request(
        url,
        headers={
            "User-Agent": "m39-coverage-monitoring/1.0",
            "Accept": "application/json",
        },
    )

    try:
        with urlopen(request, timeout=6) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except Exception:
        return []

    results = []
    for item in payload:
        lat = item.get("lat")
        lon = item.get("lon")
        if not lat or not lon:
            continue

        result = {
            "type": "real_map",
            "title": item.get("name") or item.get("display_name", "Xarita natijasi").split(",")[0],
            "description": item.get("display_name", "OpenStreetMap natijasi"),
            "center": [float(lat), float(lon)],
            "source": "OpenStreetMap",
        }

        bounding_box = item.get("boundingbox")
        if bounding_box and len(bounding_box) == 4:
            south, north, west, east = [float(value) for value in bounding_box]
            result["bounds"] = [[south, west], [north, east]]

        results.append(result)

    return results


def unique_results(results):
    seen = set()
    unique = []
    for result in results:
        key = (result["type"], result["title"], tuple(result.get("center", [])))
        if key in seen:
            continue
        seen.add(key)
        unique.append(result)
    return unique


def search_m39(query):
    if not query or len(query.strip()) < 2:
        return []

    results = []
    for item in SEARCH_ITEMS:
        if item_matches(query, item):
            results.append({key: value for key, value in item.items() if key != "keywords"})

    bts_matches = BTS.query.filter(BTS.name.ilike(f"%{query.strip()}%")).limit(10).all()
    for station in bts_matches:
        results.append(
            {
                "type": "bts",
                "title": station.name,
                "description": f"BTS stansiya, radius {station.radius} km",
                "center": [station.latitude, station.longitude],
                "bts": station.to_dict(),
            }
        )

    if not results:
        results.extend(search_real_map(query))

    return unique_results(results)
