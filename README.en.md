# Online Retail II: Sales, Customer and Product Analysis

🇹🇷 [Türkçe versiyon](README.md)

An end-to-end Pandas analysis of **1 million transactions (2009–2011)** from a UK-based online gift retailer: data cleaning, revenue trends, customer segmentation (RFM), cohort analysis, market basket analysis and returns analysis.

## Key findings

| | |
|---|---|
| 📈 **Revenue** | Strong seasonality with a November peak (~£1.4M). Year-over-year growth in 2011 was only **2.2%**. |
| 👑 **Customers** | **25% of customers generate 70% of revenue.** |
| ⚠️ **Risk** | A **14%** group of formerly frequent buyers hasn't purchased in 369 days on average (£1.43M historical spend). |
| 🔁 **Return visits** | **72%** of customers come back at least once; the second order arrives after a **median of 57 days**. |
| 🧺 **Basket** | Customers buy **collections**: colour variants of the same product are bought together **25×** more often than chance. |
| ↩️ **Returns** | **77%** of the apparent 3.6% return rate comes from orders that were never fulfilled. The real return rate is **0.9%**. |

## Charts

**Monthly revenue: two years overlaid**
![Monthly revenue](reports/figures/01_aylik_gelir.png)

**RFM segments: share of customers vs share of revenue**
![RFM segments](reports/figures/02_rfm_segmentleri.png)

**Cohort analysis: customer retention**
![Cohort](reports/figures/03_kohort.png)

**Time from first to second order**
![Second order](reports/figures/04_ikinci_siparis.png)

**Product Pareto curve**
![Pareto](reports/figures/05_urun_pareto.png)

## Business questions and answers

| # | Question | Answer |
|---|---|---|
| 1 | How did revenue change? | Rises from September, peaks in November. Jan–Nov revenue grew from £8.43M to £8.61M (+2.2%). |
| 2 | Who are the most valuable customers? | Champions (25% of customers, 70% of revenue). At-risk customers (14%) should be won back. |
| 3 | Do customers come back? | ~20% of each cohort buys in any given month. Customers acquired in peak season are less loyal but return a year later in the same season. |
| 4 | When does the second order come? | Median 57 days; 64% of returning customers come back within 90 days. Loyal customers speed up: 28 days between the 9th and 10th order. |
| 5 | How concentrated is revenue across products? | The top 20% of products generate 78% of revenue; 1,052 of 4,890 products make up 80%. |
| 6 | Which products are seasonal? | Christmas decorations earn ~80% of their revenue in Sep–Nov; Easter and summer products sell in spring–summer. |
| 7 | Which products are bought together? | Colour/design variants of the same product (lift 19–25) and complementary items (bathroom & toilet signs). |
| 8 | How do returns affect net revenue? | Real returns are 0.9% of sales; half of them come from just 89 customers. |

## Recommendations

1. A loyalty programme for **Champions**: 70% of revenue depends on this group.
2. A win-back campaign for **at-risk** customers.
3. Send a second-order campaign **30–60 days after the first order**; treat customers who haven't returned within 90 days as at risk.
4. Remind seasonal customers at the **end of August**.
5. Sell colour and design variants **as sets** and plan their stock together.
6. Add an **approval step for large wholesale orders**: 77% of cancelled value comes from orders that were never fulfilled.

## Data cleaning

| Step | Rows left | Share |
|---|---|---|
| Raw data | 1,067,371 | 100.0% |
| Exact duplicates removed (34,335) | 1,033,036 | 96.8% |
| Cancellation invoices moved to a separate table | 1,013,932 | 95.0% |
| Quantity and price > 0 | 1,007,913 | 94.4% |
| Non-product codes removed (postage, fees, adjustments) | 1,003,365 | 94.0% |
| Cancelled orders removed | **997,185** | **93.4%** |

**Matching cancelled orders:** After separating cancellation rows, the original cancelled orders stayed in the sales data and inflated revenue (e.g. an order of 80,995 units, ~£168K, cancelled the same day). A simple match on customer + product + quantity flagged 12,625 rows because it ignored dates. Using `pd.merge_asof`, each cancellation was matched to the **closest preceding** order: **6,180 orders (£601,508)** were removed. The simple approach would have wrongly deleted £264K of real sales.

## Pitfalls caught during the analysis

- **Cancelled orders inflated revenue** → matched with `merge_asof`.
- **Incomplete last month:** the data ends on 9 Dec 2011, so December 2011 showed a fake drop → excluded.
- **Left censoring:** the data starts in December 2009, so that cohort included existing customers (951 customers, 35–50% retention) → excluded from averages.
- **Confounding:** products like a wall clock looked "seasonal" but were simply launched in autumn 2011 → analysis limited to products on sale for both years.
- **Return-rate illusion:** three quarters of the 3.6% return rate were order cancellations → separated by matching cancellations to orders.

## Project structure

```
online-retail-analizi/
├── data/                        # Data (not in the repo, see data/README.md)
├── notebooks/
│   ├── 01_veri_temizligi.ipynb  # Loading, cleaning, cancellation matching
│   ├── 02_analiz.ipynb          # Revenue trend, RFM, cohorts, returns
│   └── 03_ileri_analiz.ipynb    # Second order, Pareto, seasonality, basket, net contribution
├── src/
│   └── ortak.py                 # Shared helper functions
├── reports/
│   ├── figures/                 # Charts
│   └── temizlik_raporu.csv
└── requirements.txt
```

## How to run

```bash
git clone https://github.com/rasimataberksahin/online-retail-analizi.git
cd online-retail-analizi
pip install -r requirements.txt
```

1. Download the data following [data/README.md](data/README.md).
2. Run the notebooks in order: `01` → `02` → `03`.

## Tools

Python · Pandas · Matplotlib · Seaborn · JupyterLab · Parquet (PyArrow)

**Notable Pandas techniques:** `merge_asof`, self-merge (market basket), `groupby` + `transform` / `cumcount` / `diff`, `resample`, `qcut` + `rank` (RFM), `pivot_table`, `crosstab`, data validation with `assert`.

## Limitations

- The data has no **cost** information, so profit could not be calculated; net revenue (sales − real returns) was used instead.
- **Partial returns** were not matched to orders.
- Cancellations were matched only within the **same customer**; corrections booked under a different customer ID were not caught.
- **22.7%** of rows have no customer ID; they were excluded from customer-level analyses (RFM, cohorts).

## Data source

Chen, D. (2012). *Online Retail II* [Dataset]. UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/502/online+retail+ii — License: CC BY 4.0

---

**Contact:** Rasim Ataberk ŞAHİN · [LinkedIn](https://www.linkedin.com/in/rasimataberksahin)
