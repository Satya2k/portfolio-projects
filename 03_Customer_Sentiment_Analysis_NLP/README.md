# Customer Sentiment Analysis Tool

**Tools:** Python, NLTK, NLP | **Timeframe:** Sep 2025
**Resume bullet:** *Processed and classified 1,000+ unstructured customer reviews using NLP — tokenization, stop word removal, sentiment classification and generated structured insight reports. Identified top 5 recurring complaint patterns enabling targeted service improvements, demonstrating end-to-end data pipeline skills from raw text to business-ready output.*

## Business context
A B2B industrial distributor (matching the Varun Engineers SIP domain)
collects customer reviews/feedback but has no way to systematically know
*what's actually going wrong* beyond scanning them manually.

## What the project does (end-to-end NLP pipeline)
1. **Data**: 1,100 synthetic customer reviews across 12 product categories
   (`data/customer_reviews.csv`), each with a ground-truth sentiment label
   used only to validate the model (not fed into it).
2. **Preprocessing**: lowercase → remove punctuation/numbers → tokenize
   (NLTK `word_tokenize`) → remove stopwords (NLTK `stopwords` corpus).
3. **Sentiment classification**: NLTK's **VADER** (Valence Aware Dictionary
   and sEntiment Reasoner) — a lexicon-based sentiment scorer, chosen
   because it needs no labeled training data and works well on short,
   informal text like reviews.
4. **Domain-tuned lexicon**: extended VADER's default lexicon with
   B2B/industrial complaint vocabulary (e.g. "delayed", "unresponsive",
   "damaged") that the general-purpose lexicon under-weights — this alone
   lifted validation accuracy from ~60% to ~75%.
5. **Validation**: compared predictions against the ground-truth labels with
   a confusion matrix and overall accuracy.
6. **Complaint pattern extraction**: pulled the most frequent keywords from
   negative reviews and grouped them into 5 business-readable themes
   (Delivery Delays, Damaged/Quality Issues, Pricing/Invoicing Issues,
   Spec Mismatch, Support Responsiveness).
7. **Insight report**: a business-ready markdown summary with sentiment
   split, top complaint themes, and recommended actions.

## Files
- `generate_reviews.py` — synthetic review dataset generator
- `sentiment_analysis.py` — full NLP pipeline (run this)
- `data/reviews_with_sentiment.csv` — reviews + predicted sentiment + score
- `outputs/insight_report.md` — business-facing summary
- `outputs/1..6.png` — six visuals: sentiment distribution, confusion
  matrix, sentiment by category, top complaint keywords, top 5 complaint
  themes, rating vs. sentiment cross-check

## Key results (this run)
- 1,100 reviews processed
- ~75% validation accuracy vs. ground truth after domain lexicon tuning
- Top 5 complaint themes (by mention volume): Support Responsiveness,
  Pricing/Invoicing Issues, Delivery Delays, Product Reliability,
  Damaged/Quality Issues

## How to re-run
```bash
python3 generate_reviews.py
python3 sentiment_analysis.py
```
