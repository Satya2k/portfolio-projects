"""Generate 1,000+ synthetic customer reviews (B2B industrial distribution
context, matching the Varun Engineers internship domain) with realistic
complaint/praise patterns for the sentiment analysis + NLP pipeline."""
import numpy as np
import pandas as pd

np.random.seed(3)

positive_templates = [
    "Delivery was on time and the {item} quality was excellent.",
    "Great service, the {item} arrived well packaged and worked perfectly.",
    "Very satisfied with the {item}, pricing was fair and support was responsive.",
    "The sales team helped us choose the right {item}, smooth experience overall.",
    "Consistent quality on {item} orders, will definitely reorder.",
    "Quick turnaround on our {item} order, no complaints at all.",
    "Excellent after-sales support for the {item}, resolved our query same day.",
    "The {item} met all our technical specifications, very reliable vendor.",
]
negative_templates = [
    "The {item} delivery was delayed by over a week, caused production issues.",
    "Received a damaged {item}, packaging was clearly insufficient.",
    "Pricing for the {item} increased without prior notice, very disappointing.",
    "The {item} did not match the specifications promised by the sales rep.",
    "Poor communication from support team regarding our {item} order status.",
    "The {item} quality has dropped compared to previous orders.",
    "Invoice for the {item} had errors and took long to correct.",
    "Order for {item} was partially fulfilled without any explanation.",
    "The {item} stopped working within a month, no proper replacement process.",
    "Customer support was unresponsive when we raised a complaint about the {item}.",
]
neutral_templates = [
    "Ordered {item} as usual, nothing particularly notable this time.",
    "The {item} order was processed, average experience overall.",
    "Standard delivery timeline for the {item}, as expected.",
    "{item} quality was okay, similar to other suppliers in the market.",
]

items = ["industrial bearings", "hydraulic pumps", "steel fasteners", "conveyor belts",
         "electric motors", "pneumatic valves", "safety equipment", "cutting tools",
         "welding rods", "packaging machinery", "lubricants", "control panels"]

rows = []
n_reviews = 1100
sentiments = np.random.choice(["positive", "negative", "neutral"], size=n_reviews, p=[0.48, 0.34, 0.18])
for i in range(n_reviews):
    item = np.random.choice(items)
    s = sentiments[i]
    if s == "positive":
        text = np.random.choice(positive_templates).format(item=item)
    elif s == "negative":
        text = np.random.choice(negative_templates).format(item=item)
    else:
        text = np.random.choice(neutral_templates).format(item=item)
    # add minor natural variation
    if np.random.rand() < 0.3:
        text += " " + np.random.choice(["Thanks.", "Please advise.", "Regards.", "Hope this helps.", ""])
    rows.append({
        "Review_ID": f"REV{i+1:04d}",
        "Customer_ID": f"CUST{np.random.randint(1, 48):03d}",
        "Item_Category": item,
        "Review_Text": text.strip(),
        "True_Label": s,  # ground-truth label used only for pipeline validation, not fed to the model
        "Rating_Stars": {"positive": np.random.choice([4, 5], p=[0.3, 0.7]),
                          "negative": np.random.choice([1, 2], p=[0.6, 0.4]),
                          "neutral": 3}[s],
    })

reviews_df = pd.DataFrame(rows)
reviews_df.to_csv("/home/claude/proj3/data/customer_reviews.csv", index=False)
print(reviews_df.shape)
print(reviews_df["True_Label"].value_counts())
