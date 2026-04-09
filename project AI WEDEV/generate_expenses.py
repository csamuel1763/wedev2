import pandas as pd
import random
from datetime import datetime, timedelta

categories = [
    "Food",
    "Travel",
    "Shopping",
    "Entertainment",
    "Education",
    "Health",
    "Others"
]

descriptions = {
    "Food": ["Lunch", "Dinner", "Snacks", "Breakfast"],
    "Travel": ["Bus", "Auto", "Metro", "Taxi"],
    "Shopping": ["Clothes", "Shoes", "Accessories"],
    "Entertainment": ["Movie", "Games", "Concert"],
    "Education": ["Books", "Course", "Stationery"],
    "Health": ["Medicine", "Doctor visit"],
    "Others": ["Misc"]
}

rows = []

start_date = datetime(2026, 1, 1)

for i in range(120):   # generates 120 records
    category = random.choice(categories)
    amount = random.randint(50, 1500)

    row = {
        "date": (start_date + timedelta(days=i)).strftime("%Y-%m-%d"),
        "category": category,
        "amount": amount,
        "description": random.choice(descriptions[category])
    }

    rows.append(row)

df = pd.DataFrame(rows)

df.to_csv("data/expenses.csv", index=False)

print("✅ 120 expense records generated successfully!")

def get_spending_behavior(df):
    total_spent = df['amount'].sum()
    avg_daily = total_spent / 120  # since 120 days
    
    if avg_daily < 500:
        return "Saver"
    elif avg_daily < 1000:
        return "Moderate Spender"
    else:
        return "Big Spender"