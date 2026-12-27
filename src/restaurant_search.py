"""Hiện thực hóa UC-OD-01 (#8): Tìm kiếm món ăn và lọc nhà hàng theo khoảng cách."""
import math
import unicodedata


def _normalize(text: str) -> str:
    # Hỗ trợ tìm kiếm tiếng Việt cả có dấu và không dấu (AC #1)
    text = text.lower().replace("đ", "d")
    return "".join(
        ch for ch in unicodedata.normalize("NFD", text) if unicodedata.category(ch) != "Mn"
    )


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    )
    return round(2 * r * math.asin(math.sqrt(a)), 2)


def search_restaurants(restaurants: list[dict], keyword: str, user_lat: float, user_lon: float, max_km: float = 10.0) -> list[dict]:
    q = _normalize(keyword.strip())
    results = []
    for item in restaurants:
        dist = haversine_km(user_lat, user_lon, item["lat"], item["lon"])
        if dist > max_km:
            continue
        haystack = _normalize(f"{item['name']} {' '.join(item.get('dishes', []))}")
        if q and q not in haystack:
            continue
        results.append({
            **item,
            "distance_km": dist,
            "eta_minutes": int(12 + dist * 3),
            "can_order": bool(item.get("is_open", False)),
            "status_badge": "Đang mở cửa" if item.get("is_open") else "Đã đóng cửa",
        })
    return sorted(results, key=lambda x: x["distance_km"])


if __name__ == "__main__":
    sample = [
        {"name": "Bún Chả Hương Liên", "dishes": ["Bún chả", "Nem cua bể"], "lat": 21.5850, "lon": 105.8065, "is_open": True},
        {"name": "Bún Chả Đêm", "dishes": ["Bún chả"], "lat": 21.5950, "lon": 105.8150, "is_open": False},
    ]
    found = search_restaurants(sample, "bun cha", 21.5845, 105.8060)
    assert len(found) == 2
    assert found[0]["distance_km"] <= found[1]["distance_km"]
    assert found[0]["can_order"] is True and found[1]["status_badge"] == "Đã đóng cửa"
    print("Self-check UC-OD-01 passed.")
