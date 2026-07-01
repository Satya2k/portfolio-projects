# Inventory Optimization — EOQ & Demand Forecasting

**Tools:** Python (Pandas, NumPy, Matplotlib) | **Timeframe:** Nov 2025
**Resume bullet:** *Built a demand forecasting pipeline using 14-day rolling averages and applied EOQ + reorder-point logic across multiple product SKUs to minimise stockout risk and total ordering cost. Analyzed city-level order quantities and profitability trends; generated 8 visualisations communicating inventory decisions to a non-technical business audience.*

## Business context
A silk/textile-style multi-city distribution business (6 cities, 40 SKUs
across 6 categories) needs to know: *how much of each SKU to order, and
when* — without overstocking cash into slow-moving inventory or under-
stocking and losing festive-season sales.

## What the project does
1. **Data**: 180 days of daily order-level data across 6 cities × 40 SKUs
   (`data/daily_orders.csv`), with unit cost, ordering cost, and holding
   cost assumptions per SKU (`data/sku_master.csv`).
2. **Demand forecasting**: a 14-day rolling average of daily demand per SKU
   is used as the near-term forecast (simple, explainable, robust to
   day-to-day noise — appropriate for an SME without a data science team).
3. **EOQ (Economic Order Quantity)**:
   `EOQ = sqrt(2 × Annual Demand × Ordering Cost / Holding Cost per unit)`
4. **Reorder Point & Safety Stock** (95% service level, z = 1.65):
   `Safety Stock = z × σ(daily demand) × sqrt(lead time)`
   `Reorder Point = (avg daily demand × lead time) + Safety Stock`
5. **ABC classification**: SKUs ranked by annual inventory value; top ~70%
   of value = A, next ~20% = B, remaining = C (Pareto rule).
6. **Slow-moving flag**: SKUs with inventory turnover < 1.4× flagged for
   liquidation/promotion review.
7. **City & category profitability**: order volume vs. margin by city, and
   revenue/profit by category.

## Files
- `generate_data.py` — synthetic but realistic data generator
- `eoq_forecasting_analysis.py` — full analysis pipeline (run this)
- `data/eoq_reorder_analysis.csv` — final SKU-level EOQ/ROP/ABC output table
- `data/city_summary.csv`, `data/category_summary.csv` — rollups
- `visuals/1..8.png` — the 8 visualizations, ready for a slide deck or portfolio page

## Key results (this run)
- 11 of 40 SKUs (≈24% of inventory value) flagged as slow-moving (turnover < 1.4×)
- ABC split: 19 A-SKUs / 11 B-SKUs / 10 C-SKUs
- Clear festive-season demand spike (Aug–Oct) visible in weekly totals — direct
  input into pre-festive purchase planning
- City-level margin varies materially even when order volume is similar,
  flagging discounting/logistics-cost differences worth investigating

## How to re-run
```bash
python3 generate_data.py
python3 eoq_forecasting_analysis.py
```
Outputs regenerate in `data/` and `visuals/`.
