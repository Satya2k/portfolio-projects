# Interview Prep — Inventory Optimization (EOQ & Demand Forecasting)

## 30-second pitch
"I built an inventory optimization tool in Python that forecasts short-term
demand using rolling averages, then calculates the Economic Order Quantity
and reorder point for each SKU so a business orders the right amount at the
right time. On top of that I did an ABC analysis and flagged slow-moving
stock, and looked at profitability by city and category. The output was 8
visuals designed for a non-technical audience — the goal was decisions, not
just numbers."

## Walkthrough (step by step, in your own words)
1. **Started with the business problem**: too much cash tied up in slow
   stock in some SKUs, and stockouts in others, especially around festive
   season demand spikes.
2. **Built/used order-level data**: date, city, SKU, quantity, cost, price —
   the grain a real ERP/POS export would give you.
3. **Forecasted demand**: chose a 14-day rolling average over something like
   ARIMA or Prophet deliberately — it's transparent, easy to explain to a
   business owner, and works well for short lead-time reordering decisions.
   I'd escalate to a proper time-series model only if the accuracy gain
   justified the added complexity for the audience.
4. **Calculated EOQ per SKU**: `sqrt(2DS/H)`. Needed three inputs per SKU:
   annual demand (derived from actuals), ordering cost, and holding cost
   (as a % of unit cost/year — industry rule of thumb is ~15-25%).
5. **Reorder point with safety stock**: didn't just use average lead-time
   demand — added a safety stock buffer based on demand variability (std
   dev) and a target service level (95% → z=1.65), because average-only ROP
   guarantees you'll stock out roughly half the time.
6. **ABC + slow-mover analysis**: layered classic 80/20 Pareto logic on top
   so the business knows which ~20% of SKUs deserve the tightest control,
   and which SKUs are quietly eating working capital.
7. **City/category cuts**: pulled in profitability, not just volume — high
   order volume with thin margin is a different problem than low volume
   with healthy margin.
8. **Visualized for a business audience**: no raw tables in the final
   output — bar charts, Pareto charts, stacked reorder-point bars — each one
   answers a specific "so what."

## Likely interview questions & how to answer

**Q: Why EOQ instead of just ordering more often in smaller batches?**
A: EOQ balances two costs that move in opposite directions — ordering cost
(more orders = more cost) and holding cost (more inventory = more cost). The
EOQ formula finds the order size that minimizes their sum. Smaller batches
lower holding cost but raise ordering/logistics cost, and vice versa.

**Q: What are the limitations of EOQ in practice?**
A: EOQ assumes constant demand and lead time, no quantity discounts, and no
storage capacity constraints. In practice I'd combine EOQ as a *starting
point* with judgment for seasonal SKUs (like festive-demand items) where
demand isn't stable — you don't want to blindly reorder EOQ quantities right
before or after a demand spike.

**Q: How did you choose the safety stock / service level?**
A: 95% service level is a common SME default — it means you'll stock out on
roughly 1 order cycle in 20. I calculated safety stock as z × std dev of
daily demand × sqrt(lead time), which accounts for both demand variability
and lead time length — a longer or more variable lead time needs a bigger
buffer.

**Q: How would you validate the forecast was actually good?**
A: I'd hold out the most recent 2-4 weeks, forecast against that window, and
check MAPE (mean absolute percentage error) or compare forecasted vs.
actual reorder timing. In this project the rolling average is intentionally
simple/interpretable rather than optimized for lowest error — I'd flag that
as the next iteration if the business wanted higher forecast accuracy.

**Q: What would you change with more time/data?**
A: 1) Use actual supplier lead-time variability instead of a fixed number
per SKU. 2) Model festive-period demand separately (a rolling average lags
behind sudden spikes). 3) Add quantity-discount tiers into the EOQ model if
suppliers offer them. 4) Move from CSV to a live connection so ROP alerts
trigger automatically.

**Q: Why Python and not just Excel for this?**
A: Excel is fine for a single SKU; doing EOQ/ROP/ABC/turnover across 40+
SKUs with recalculation every time new sales data lands is much faster and
less error-prone in Pandas — plus it's directly reusable/automatable.

## Numbers to have ready
- 40 SKUs, 6 cities, 180 days of order data
- 11 SKUs (~24% of inventory value) flagged slow-moving (turnover < 1.4×)
- 95% target service level (z = 1.65) for safety stock
- 8 visuals delivered: demand forecast, EOQ vs. current ordering, reorder
  point composition, ABC Pareto, turnover ranking, city orders vs. margin,
  category revenue/profit, weekly seasonality
