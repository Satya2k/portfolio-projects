# Interview Prep — Customer Sentiment Analysis Tool

## 30-second pitch
"I built an NLP pipeline that takes raw, unstructured customer reviews,
cleans and tokenizes the text, classifies sentiment using NLTK's VADER, and
extracts the top recurring complaint themes — all packaged into a business-
readable insight report. The interesting part was tuning the sentiment
lexicon for the specific industrial-distribution domain, which improved
validation accuracy from about 60% to 75%."

## Walkthrough (step by step)
1. **Started from raw text**, not clean data — real reviews have typos,
   inconsistent casing, mixed punctuation, and irrelevant filler ("thanks",
   "regards").
2. **Preprocessing**: lowercased everything, stripped punctuation/numbers
   with regex, tokenized with NLTK's `word_tokenize`, and removed stopwords
   using NLTK's built-in English stopword list plus a couple of
   domain-specific low-signal words ("order", "item").
3. **Chose VADER over a supervised classifier deliberately**: VADER is
   lexicon-based, so it needs zero labeled training data — appropriate when
   you don't already have thousands of hand-labeled reviews, which is the
   realistic SME situation.
4. **Validated against ground truth**: even though VADER doesn't need
   labels to run, I still needed labels to know if it was *any good*. Built
   a confusion matrix and found the base VADER lexicon under-called
   negative sentiment on domain words like "delayed" and "unresponsive"
   that aren't strongly negative in general English but are strongly
   negative in a B2B service complaint.
5. **Domain lexicon tuning**: extended `sia.lexicon` with a small dictionary
   of domain terms and manually-assigned sentiment weights. This is a
   lightweight, explainable way to adapt a general-purpose tool without
   retraining a model — accuracy went from ~60% to ~75%.
6. **Complaint theme extraction**: rather than stopping at "keyword
   frequency," grouped raw keywords into 5 named business themes so a
   non-technical stakeholder gets "Support Responsiveness is your #1
   problem," not a word cloud they have to interpret themselves.
7. **Packaged output as a report**, not just a notebook — sentiment split,
   themes, and 4 recommended actions tied directly to the data.

## Likely interview questions & how to answer

**Q: Why VADER instead of a machine learning classifier or a transformer
model (like BERT)?**
A: VADER doesn't need labeled training data, runs instantly with no GPU,
and is fully interpretable — you can see exactly which words drove a score.
For a first-pass tool for an SME with no existing labeled review dataset,
that's the right trade-off. If I had a few thousand labeled reviews and
needed higher accuracy or nuance (sarcasm, mixed sentiment in one review),
I'd move to a fine-tuned transformer classifier.

**Q: How did you validate the model if you don't normally have ground truth
for real customer reviews?**
A: In this project I used labeled ground truth specifically to validate the
pipeline design. In a real deployment without labels, I'd manually label a
random sample of ~100-200 reviews as a spot-check set, and also sanity-check
predicted sentiment against an available proxy like star ratings.

**Q: What are the limitations of a lexicon-based approach?**
A: It struggles with sarcasm, negation edge cases, and domain jargon it
hasn't seen — which is exactly why the accuracy jumped after I added
domain-specific terms. It also treats each review independently — it won't
catch patterns like "this is the third time this has happened," which a
context-aware model or manual review triage would.

**Q: How did you decide what counted as a "top complaint theme" rather than
just top keywords?**
A: Raw keyword counts are noisy and not directly actionable — "team" or
"order" showing up often doesn't tell you what to fix. I manually grouped
frequently co-occurring keywords into named operational themes (e.g.
"delayed" + "week" → Delivery Delays) so the output maps to something a
business can actually act on, like an SLA change or a QC step.

**Q: What would you improve with more time?**
A: 1) Move to a supervised model once enough labeled data exists.
2) Add aspect-based sentiment (sentiment *per complaint theme* within a
single review, not just one score per review). 3) Automate the
keyword-to-theme mapping with topic modeling (e.g. LDA) instead of manual
grouping, though manual grouping is more explainable for a first version.

## Numbers to have ready
- 1,100 reviews processed, 12 product categories
- Preprocessing: tokenization + stopword removal (NLTK)
- Model: NLTK VADER, lexicon extended with ~20 domain-specific terms
- Accuracy vs. ground truth: ~60% baseline → ~75% after domain tuning
- Top 5 complaint themes identified from negative reviews
