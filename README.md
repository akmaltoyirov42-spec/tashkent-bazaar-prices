# tashkent bazaar prices

![Python](https://img.shields.io/badge/python-3.11-blue)
![pandas](https://img.shields.io/badge/pandas-2.2-green)

still new to ML, just practicing pandas. tracked food prices at 4 tashkent bazaars (chorsu, alay, yunusabad, mirobod) for the whole year of 2024.

12 products — non, beef, mutton, chicken, rice, onion, potato, tomato, carrot, watermelon, apple, grapes.

> the data is generated based on rough real prices i remember. not official numbers.

---

## what i wanted to find out

- is chorsu actually cheaper than mirobod
- how much does tarvuz price change between summer and winter
- can you see inflation in the data

---

## what i found

- chorsu ~8% cheaper than average, mirobod ~12% more expensive
- watermelon is **5x more expensive in winter** than in summer
- non-seasonal stuff (meat, rice, bread) went up ~10% over the year — inflation
- buying mutton at mirobod costs 20% more than at chorsu

---

## new pandas stuff i learned

- `groupby().transform()` to fill NaN with per-group median
- IQR rule (q3 + 3*iqr) for catching obvious typos
- `pivot_table` for side-by-side bazaar comparison
- `dt.to_period('M')` for grouping by month

---

## run it

```bash
git clone https://github.com/akmaltoyirov42-spec/tashkent-bazaar-prices.git
cd tashkent-bazaar-prices
pip install -r requirements.txt

python data/generate.py
jupyter notebook analysis.ipynb
```

---

pandas, numpy, matplotlib, jupyter
