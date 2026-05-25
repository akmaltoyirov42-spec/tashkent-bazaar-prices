"""
Generate a realistic bazaar prices dataset.
4 Tashkent bazaars, 12 common products, daily prices for 2024.
Based on rough real-life prices in UZS.
"""
import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)

bazaars = ['Chorsu', 'Alay', 'Yunusabad', 'Mirobod']

# base prices in UZS per kg/unit (rough 2024 numbers)
products = {
    'non':         {'base': 3000,  'unit': 'piece', 'category': 'bread',   'seasonal': False},
    'beef':        {'base': 85000, 'unit': 'kg',    'category': 'meat',    'seasonal': False},
    'mutton':      {'base': 95000, 'unit': 'kg',    'category': 'meat',    'seasonal': False},
    'chicken':     {'base': 35000, 'unit': 'kg',    'category': 'meat',    'seasonal': False},
    'rice':        {'base': 18000, 'unit': 'kg',    'category': 'grain',   'seasonal': False},
    'onion':       {'base': 4000,  'unit': 'kg',    'category': 'veg',     'seasonal': True},
    'potato':      {'base': 5000,  'unit': 'kg',    'category': 'veg',     'seasonal': True},
    'tomato':      {'base': 12000, 'unit': 'kg',    'category': 'veg',     'seasonal': True},
    'carrot':      {'base': 4500,  'unit': 'kg',    'category': 'veg',     'seasonal': True},
    'watermelon':  {'base': 6000,  'unit': 'kg',    'category': 'fruit',   'seasonal': True},
    'apple':       {'base': 14000, 'unit': 'kg',    'category': 'fruit',   'seasonal': True},
    'grapes':      {'base': 22000, 'unit': 'kg',    'category': 'fruit',   'seasonal': True},
}

# bazaar price multipliers — Chorsu cheapest, Mirobod priciest
bazaar_mult = {'Chorsu': 0.92, 'Alay': 1.00, 'Yunusabad': 1.05, 'Mirobod': 1.12}

dates = pd.date_range('2024-01-01', '2024-12-31', freq='D')

rows = []
for date in dates:
    month = date.month
    # inflation drift over the year (~10% by december)
    inflation = 1 + (date.dayofyear / 365) * 0.10

    for product, info in products.items():
        # seasonal factor
        if info['seasonal']:
            if product in ['watermelon']:
                # cheap in summer (jun-sep), expensive winter
                season = 0.5 if 6 <= month <= 9 else 2.5
            elif product in ['tomato', 'grapes']:
                season = 0.7 if 7 <= month <= 10 else 1.5
            elif product in ['apple']:
                season = 0.8 if 9 <= month <= 12 else 1.3
            elif product in ['onion', 'potato', 'carrot']:
                season = 0.85 if 8 <= month <= 11 else 1.2
            else:
                season = 1.0
        else:
            season = 1.0

        for bazaar in bazaars:
            base = info['base']
            price = base * inflation * season * bazaar_mult[bazaar]
            # daily noise
            price *= rng.normal(1.0, 0.04)
            price = max(500, round(price, -2))   # round to 100s

            rows.append({
                'date':       date.date(),
                'bazaar':     bazaar,
                'product':    product,
                'category':   info['category'],
                'unit':       info['unit'],
                'price_uzs':  int(price),
            })

df = pd.DataFrame(rows)

# inject some realistic mess
# 1. random missing prices (vendor was absent)
miss_idx = rng.choice(len(df), size=int(len(df) * 0.02), replace=False)
df.loc[miss_idx, 'price_uzs'] = np.nan

# 2. a few obviously bad rows (typo - extra zero)
typo_idx = rng.choice(len(df), size=15, replace=False)
df.loc[typo_idx, 'price_uzs'] = df.loc[typo_idx, 'price_uzs'] * 10

# 3. inconsistent bazaar names (whitespace)
ws_idx = rng.choice(len(df), size=50, replace=False)
df.loc[ws_idx, 'bazaar'] = ' ' + df.loc[ws_idx, 'bazaar']

OUT = Path(__file__).parent / 'bazaar_prices.csv'
df.to_csv(OUT, index=False)
print(f"saved {len(df)} rows -> {OUT}")
print(df.head())
