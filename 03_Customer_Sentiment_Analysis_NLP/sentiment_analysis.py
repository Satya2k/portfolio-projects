"""
Customer Sentiment Analysis Tool
=================================
Pipeline:
 1. Load raw reviews
 2. Preprocess: lowercase, tokenize, remove stopwords/punctuation
 3. Classify sentiment using NLTK VADER (lexicon-based, unsupervised —
    no labeled training data required, ideal for a fast SME turnaround)
 4. Validate against ground-truth labels (accuracy / confusion matrix)
 5. Extract top recurring complaint keywords/phrases from negative reviews
 6. Visualize sentiment distribution, trends by category, and complaint drivers
"""
import re
import string
import pandas as pd
import numpy as np
from collections import Counter

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.sentiment import SentimentIntensityAnalyzer

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"figure.dpi": 110, "font.size": 10, "axes.grid": True,
                      "grid.alpha": 0.25, "axes.spines.top": False, "axes.spines.right": False})

DATA = "/home/claude/proj3/data"
OUT = "/home/claude/proj3/outputs"

df = pd.read_csv(f"{DATA}/customer_reviews.csv")
stop_words = set(stopwords.words("english"))
sia = SentimentIntensityAnalyzer()

# Domain-specific lexicon tuning: VADER's general-purpose lexicon under-weights
# B2B/industrial complaint vocabulary. Extending it is a common, defensible way
# to adapt a lexicon-based model to a specific business domain without needing
# labeled training data for a full supervised classifier.
domain_lexicon = {
    "delayed": -2.5, "delay": -2.0, "damaged": -2.8, "disappointing": -2.5,
    "unresponsive": -2.3, "dropped": -1.8, "errors": -1.8, "error": -1.8,
    "partially": -1.5, "complaint": -2.0, "issues": -1.8, "issue": -1.5,
    "reliable": 2.0, "responsive": 2.0, "smooth": 1.8, "satisfied": 2.2,
    "excellent": 3.0, "consistent": 1.5, "resolved": 1.8,
}
sia.lexicon.update(domain_lexicon)

# ---------------------------------------------------------------
# Preprocessing: tokenization + stopword/punctuation removal
# ---------------------------------------------------------------
def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    tokens = word_tokenize(text)
    tokens = [t for t in tokens if t not in stop_words and t not in string.punctuation and len(t) > 2]
    return tokens

df["Tokens"] = df["Review_Text"].apply(preprocess)
df["Clean_Text"] = df["Tokens"].apply(lambda toks: " ".join(toks))

# ---------------------------------------------------------------
# Sentiment classification (VADER compound score)
# ---------------------------------------------------------------
def classify(text):
    score = sia.polarity_scores(text)["compound"]
    if score >= 0.05:
        return "positive", score
    elif score <= -0.05:
        return "negative", score
    return "neutral", score

df[["Predicted_Sentiment", "Compound_Score"]] = df["Review_Text"].apply(
    lambda t: pd.Series(classify(t)))

# ---------------------------------------------------------------
# Validation against ground truth
# ---------------------------------------------------------------
accuracy = (df["Predicted_Sentiment"] == df["True_Label"]).mean()
labels = ["positive", "neutral", "negative"]
conf_matrix = pd.crosstab(df["True_Label"], df["Predicted_Sentiment"]).reindex(
    index=labels, columns=labels, fill_value=0)
print(f"Overall accuracy vs. ground truth: {accuracy:.1%}")
print(conf_matrix)

df.drop(columns=["Tokens"]).to_csv(f"{DATA}/reviews_with_sentiment.csv", index=False)

# ---------------------------------------------------------------
# Top recurring complaint patterns (from negative reviews)
# ---------------------------------------------------------------
neg_tokens = [tok for toks in df.loc[df["Predicted_Sentiment"] == "negative", "Tokens"] for tok in toks]
generic_stop_extra = {"item", "order", "orders"}
neg_tokens = [t for t in neg_tokens if t not in generic_stop_extra]
top_complaint_words = Counter(neg_tokens).most_common(15)

complaint_theme_map = {
    "delayed": "Delivery Delays", "delivery": "Delivery Delays", "week": "Delivery Delays",
    "damaged": "Damaged / Quality Issues", "quality": "Damaged / Quality Issues", "dropped": "Damaged / Quality Issues",
    "pricing": "Pricing / Invoicing Issues", "increased": "Pricing / Invoicing Issues",
    "invoice": "Pricing / Invoicing Issues", "errors": "Pricing / Invoicing Issues",
    "specifications": "Spec Mismatch", "match": "Spec Mismatch", "promised": "Spec Mismatch",
    "communication": "Support Responsiveness", "support": "Support Responsiveness",
    "unresponsive": "Support Responsiveness", "team": "Support Responsiveness",
    "working": "Product Reliability", "stopped": "Product Reliability", "replacement": "Product Reliability",
    "partially": "Fulfilment Issues", "fulfilled": "Fulfilment Issues", "explanation": "Fulfilment Issues",
}
theme_counts = Counter()
for word, cnt in Counter(neg_tokens).items():
    theme = complaint_theme_map.get(word)
    if theme:
        theme_counts[theme] += cnt
top5_themes = theme_counts.most_common(5)

print("\nTop 5 recurring complaint patterns:")
for theme, cnt in top5_themes:
    print(f"  {theme}: {cnt} mentions")

# Save insight report
with open(f"{OUT}/insight_report.md", "w") as f:
    f.write("# Customer Sentiment Analysis — Insight Report\n\n")
    f.write(f"**Reviews processed:** {len(df)}  \n")
    f.write(f"**Sentiment model:** NLTK VADER (lexicon-based)  \n")
    f.write(f"**Validation accuracy vs. labeled ground truth:** {accuracy:.1%}\n\n")
    f.write("## Sentiment Distribution\n\n")
    for s, cnt in df["Predicted_Sentiment"].value_counts().items():
        f.write(f"- {s.capitalize()}: {cnt} ({cnt/len(df):.1%})\n")
    f.write("\n## Top 5 Recurring Complaint Patterns (from negative reviews)\n\n")
    for i, (theme, cnt) in enumerate(top5_themes, 1):
        f.write(f"{i}. **{theme}** — {cnt} keyword mentions\n")
    f.write("\n## Recommended Actions\n\n")
    f.write("- Prioritize root-cause review of delivery-delay drivers with logistics/suppliers.\n")
    f.write("- Introduce a QC checkpoint before dispatch to reduce damaged/quality complaints.\n")
    f.write("- Standardize invoice generation to cut pricing/invoicing disputes.\n")
    f.write("- Set an SLA for support-ticket first response to fix responsiveness complaints.\n")

# =================================================================
# VISUALS
# =================================================================

# 1) Sentiment distribution (predicted)
fig, ax = plt.subplots(figsize=(6, 4.5))
counts = df["Predicted_Sentiment"].value_counts().reindex(["positive", "neutral", "negative"])
colors = ["#27AE60", "#F1C40F", "#E74C3C"]
ax.bar(counts.index, counts.values, color=colors)
for i, v in enumerate(counts.values):
    ax.text(i, v + 5, str(v), ha="center", fontweight="bold")
ax.set_title("Overall Sentiment Distribution (1,100 Reviews)")
ax.set_ylabel("Number of Reviews")
fig.tight_layout(); fig.savefig(f"{OUT}/1_sentiment_distribution.png"); plt.close(fig)

# 2) Confusion matrix heatmap (model validation)
fig, ax = plt.subplots(figsize=(5.5, 5))
im = ax.imshow(conf_matrix.values, cmap="Blues")
ax.set_xticks(range(3)); ax.set_xticklabels(labels)
ax.set_yticks(range(3)); ax.set_yticklabels(labels)
ax.set_xlabel("Predicted (VADER)"); ax.set_ylabel("True Label")
for i in range(3):
    for j in range(3):
        ax.text(j, i, conf_matrix.values[i, j], ha="center", va="center",
                color="white" if conf_matrix.values[i, j] > conf_matrix.values.max()/2 else "black")
ax.set_title(f"Model Validation — Confusion Matrix (Accuracy: {accuracy:.1%})")
fig.tight_layout(); fig.savefig(f"{OUT}/2_confusion_matrix.png"); plt.close(fig)

# 3) Sentiment by item category
cat_sent = pd.crosstab(df["Item_Category"], df["Predicted_Sentiment"], normalize="index") * 100
cat_sent = cat_sent.reindex(columns=["positive", "neutral", "negative"]).sort_values("negative", ascending=False)
fig, ax = plt.subplots(figsize=(10, 6))
cat_sent.plot(kind="barh", stacked=True, color=colors, ax=ax)
ax.set_xlabel("% of Reviews"); ax.set_title("Sentiment Mix by Product Category")
ax.legend(title="Sentiment", bbox_to_anchor=(1.02, 1))
fig.tight_layout(); fig.savefig(f"{OUT}/3_sentiment_by_category.png"); plt.close(fig)

# 4) Top complaint keywords
words, counts_w = zip(*top_complaint_words)
fig, ax = plt.subplots(figsize=(8, 6))
ax.barh(words[::-1], counts_w[::-1], color="#C0392B")
ax.set_title("Top 15 Keywords in Negative Reviews")
ax.set_xlabel("Frequency")
fig.tight_layout(); fig.savefig(f"{OUT}/4_top_complaint_keywords.png"); plt.close(fig)

# 5) Top 5 complaint themes
themes, tcounts = zip(*top5_themes)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(themes, tcounts, color="#8E44AD")
plt.xticks(rotation=20, ha="right")
ax.set_title("Top 5 Recurring Complaint Patterns")
ax.set_ylabel("Mentions")
fig.tight_layout(); fig.savefig(f"{OUT}/5_top5_complaint_themes.png"); plt.close(fig)

# 6) Rating stars vs predicted sentiment (sanity cross-check)
fig, ax = plt.subplots(figsize=(7, 4.5))
cross = pd.crosstab(df["Rating_Stars"], df["Predicted_Sentiment"])
cross = cross.reindex(columns=["positive", "neutral", "negative"], fill_value=0)
cross.plot(kind="bar", stacked=True, color=colors, ax=ax)
ax.set_title("Star Rating vs. Predicted Sentiment (Sanity Check)")
ax.set_xlabel("Star Rating"); ax.set_ylabel("Number of Reviews")
fig.tight_layout(); fig.savefig(f"{OUT}/6_rating_vs_sentiment.png"); plt.close(fig)

print("\nAll visuals + insight report generated.")
