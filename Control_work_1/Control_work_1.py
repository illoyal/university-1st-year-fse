import re
import requests

url = "https://catalog.api.onliner.by/search/dram"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
}

best = {"DDR3": None, "DDR4": None, "DDR5": None}

for page in range(1, 20):
    params = {"order": "price:asc", "page": page}
    r = requests.get(url, params=params, headers=headers, timeout=10)
    r.raise_for_status()
    res = r.json()

    products = res.get("products", [])
    if not products:
        break

    for p in products:
        prices = p.get("prices")
        if not prices or not prices.get("price_min"):
            continue

        name = p.get("full_name", "").strip()
        desc = p.get("description", "")

        ddr_match = re.search(r"\b(DDR[345])\b", f"{name} {desc}", re.I)
        if not ddr_match:
            continue
        ddr = ddr_match.group(1).upper()

        kit = re.search(r"(\d+)\s*[xх*]\s*(\d+)\s*ГБ", name, re.I)
        single = re.search(r"\b(\d+)\s*ГБ\b", name, re.I)

        if kit:
            gb = int(kit.group(1)) * int(kit.group(2))
        elif single:
            gb = int(single.group(1))
        else:
            continue

        if gb <= 0:
            continue

        price = float(prices["price_min"]["amount"])
        per_gb = round(price / gb, 2)

        if best[ddr] is None or per_gb < best[ddr]["per_gb"]:
            best[ddr] = {
                "name": name,
                "gb": gb,
                "price": price,
                "per_gb": per_gb,
                "link": p.get("html_url", ""),
            }

    if page >= res.get("page", {}).get("last", 1):
        break

for ddr, x in best.items():
    if x:
        print(f"{ddr}: {x['name']}")
        print(f"   Цена: {x['price']} BYN | Объем: {x['gb']} ГБ | Выгода: {x['per_gb']} BYN/ГБ")
        print(f"   Ссылка: {x['link']}\n")
