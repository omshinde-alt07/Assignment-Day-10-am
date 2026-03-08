from collections import defaultdict
from typing import Dict, List, Any


catalog: Dict[str, Dict[str, Any]] = {
    "SKU001": {"name": "Laptop", "price": 65000, "category": "electronics",
               "stock": 15, "rating": 4.5, "tags": ["computer", "work"]},

    "SKU002": {"name": "Smartphone", "price": 30000, "category": "electronics",
               "stock": 10, "rating": 4.3, "tags": ["mobile", "android"]},

    "SKU003": {"name": "Headphones", "price": 2500, "category": "electronics",
               "stock": 0, "rating": 4.1, "tags": ["music", "audio"]},

    "SKU004": {"name": "T-shirt", "price": 800, "category": "clothing",
               "stock": 20, "rating": 3.8, "tags": ["casual", "summer"]},

    "SKU005": {"name": "Jeans", "price": 2000, "category": "clothing",
               "stock": 5, "rating": 4.0, "tags": ["denim", "casual"]},

    "SKU006": {"name": "Jacket", "price": 3500, "category": "clothing",
               "stock": 0, "rating": 4.2, "tags": ["winter", "fashion"]},

    "SKU007": {"name": "Python Programming", "price": 900, "category": "books",
               "stock": 12, "rating": 4.7, "tags": ["programming", "python"]},

    "SKU008": {"name": "Data Science Handbook", "price": 1200, "category": "books",
               "stock": 8, "rating": 4.6, "tags": ["data", "machinelearning"]},

    "SKU009": {"name": "Mystery Novel", "price": 450, "category": "books",
               "stock": 0, "rating": 3.9, "tags": ["fiction", "story"]},

    "SKU010": {"name": "Chocolate", "price": 200, "category": "food",
               "stock": 50, "rating": 4.4, "tags": ["sweet", "snack"]},

    "SKU011": {"name": "Coffee", "price": 350, "category": "food",
               "stock": 40, "rating": 4.6, "tags": ["drink", "energy"]},

    "SKU012": {"name": "Green Tea", "price": 250, "category": "food",
               "stock": 0, "rating": 4.1, "tags": ["drink", "healthy"]},

    "SKU013": {"name": "Tablet", "price": 22000, "category": "electronics",
               "stock": 6, "rating": 4.2, "tags": ["mobile", "computer"]},

    "SKU014": {"name": "Sneakers", "price": 3000, "category": "clothing",
               "stock": 9, "rating": 4.3, "tags": ["sports", "fashion"]},

    "SKU015": {"name": "Cookbook", "price": 700, "category": "books",
               "stock": 7, "rating": 4.0, "tags": ["cooking", "food"]},
}


def search_by_tag(catalog: Dict, tag: str) -> List[Dict]:
    if not catalog:
        return []

    tag_map = defaultdict(list)

    for sku, product in catalog.items():
        for t in product.get("tags", []):
            tag_map[t].append(product)

    return tag_map.get(tag, [])



def out_of_stock(catalog: Dict) -> Dict:
    return {
        sku: p for sku, p in catalog.items()
        if p.get("stock", 0) == 0
    }


def price_range(catalog: Dict, min_price: float, max_price: float) -> Dict:
    if min_price > max_price:
        min_price, max_price = max_price, min_price

    return {
        sku: p for sku, p in catalog.items()
        if min_price <= p.get("price", 0) <= max_price
    }



def category_summary(catalog: Dict) -> Dict:
    if not catalog:
        return {}

    summary = defaultdict(list)

    for product in catalog.values():
        category = product.get("category")
        summary[category].append(product)

    result = {}

    for category, items in summary.items():
        count = len(items)
        avg_price = sum(p.get("price", 0) for p in items) / count
        avg_rating = sum(p.get("rating", 0) for p in items) / count

        result[category] = {
            "count": count,
            "avg_price": round(avg_price, 2),
            "avg_rating": round(avg_rating, 2)
        }

    return result



def apply_discount(catalog: Dict, category: str, percent: float) -> Dict:

    if percent < 0 or percent > 100:
        return catalog

    discount = 1 - percent / 100

    return {
        sku: {
            **p,
            "price": round(p.get("price", 0) * discount, 2)
        } if p.get("category") == category else p
        for sku, p in catalog.items()
    }

def merge_catalogs(catalog1: Dict, catalog2: Dict) -> Dict:
    if not catalog1:
        return catalog2

    if not catalog2:
        return catalog1

    return catalog1 | catalog2