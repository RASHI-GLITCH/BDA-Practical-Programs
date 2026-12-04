import csv
import json
import os
from collections import defaultdict, Counter

# 1. Analyse structured data (CSV)
with open("customers.csv", "r") as file:
    customers = list(csv.DictReader(file))

membership_data = defaultdict(list)

for customer in customers:
    membership_data[customer["membership"]].append(
        int(customer["age"])
    )

print("STRUCTURED DATA - CUSTOMER ANALYSIS")
print("Total Customers:", len(customers))

for membership, ages in membership_data.items():
    average_age = sum(ages) / len(ages)
    print(membership, "Count:", len(ages),
          "Average Age:", round(average_age, 1))


# 2. Analyse semi-structured data (JSON)
with open("transactions.json", "r") as file:
    transactions = json.load(file)

successful = [
    t for t in transactions
    if t["payment"]["status"] == "SUCCESS"
]

revenue = sum(
    item["amount"]
    for t in successful
    for item in t["items"]
)

payment_modes = Counter(
    t["payment"]["mode"] for t in transactions
)

print("\nSEMI-STRUCTURED DATA - TRANSACTION ANALYSIS")
print("Total Transactions:", len(transactions))
print("Successful Transactions:", len(successful))
print("Total Revenue: Rs.", revenue)
print("Payment Modes:", dict(payment_modes))


# 3. Analyse unstructured data (Text)
with open("reviews.txt", "r") as file:
    reviews = [line.strip() for line in file if line.strip()]

positive_words = ["excellent", "good", "great", "amazing",
                  "love", "happy", "nice", "quick"]
negative_words = ["defective", "poor", "disappointing"]

positive_count = 0
negative_count = 0

for review in reviews:
    words = review.lower().split()

    if any(word.strip(".,!") in positive_words for word in words):
        positive_count += 1

    if any(word.strip(".,!") in negative_words for word in words):
        negative_count += 1

print("\nUNSTRUCTURED DATA - REVIEW ANALYSIS")
print("Total Reviews:", len(reviews))
print("Positive Reviews:", positive_count)
print("Negative Reviews:", negative_count)


# 4. Compare file sizes
print("\nFILE SIZE COMPARISON")

for filename in ["customers.csv", "reviews.txt", "transactions.json"]:
    size = os.path.getsize(filename)
    print(filename, ":", size, "bytes")
