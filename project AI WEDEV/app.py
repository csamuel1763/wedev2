import pandas as pd

from expense_tracker import get_spending_behavior
from investment_ai import calculate_risk
from investment_ai import recommend_investment
from portfolio import portfolio_summary
from news_api import get_finance_news
from market_api import get_market_data


print("🤖 AI Personal Finance Assistant for Students\n")


# =================================================
# 1️⃣ SPENDING BEHAVIOR ANALYZER
# =================================================

print("📊 Spending Behavior Analyzer")

try:
    df = pd.read_csv("data/expenses.csv")

    behavior = get_spending_behavior(df)

    print("Your Spending Type:", behavior)

    print("\nCategory-wise Spending:")
    print(df.groupby("category")["amount"].sum())

except:
    print("Expense data not found.")


# =================================================
# 2️⃣ RISK CALCULATOR
# =================================================

print("\n🎯 Investment Risk Calculator")

savings = 5000
income = "Medium"
risk_comfort = "Medium"
goal = "Long"

risk = calculate_risk(
    savings,
    income,
    risk_comfort,
    goal
)

print("Risk Level:", risk)


# =================================================
# 3️⃣ INVESTMENT RECOMMENDATION
# =================================================

print("\n📈 Investment Recommendation")

recommendation = recommend_investment(risk)

print("Recommended Investment:", recommendation)

data = get_market_data()
print(data)

# =================================================
# 4️⃣ PORTFOLIO DASHBOARD
# =================================================

print("\n💼 Portfolio Performance")

table, total_profit = portfolio_summary()

if table.empty:
    print("No portfolio data available.")
else:
    print("\nPortfolio Details:\n")
    print(table)

    if total_profit >= 0:
        print("\nTotal Profit: ₹", total_profit)
    else:
        print("\nTotal Loss: ₹", total_profit)
        
print("\n📰 Latest Finance News\n")

news = get_finance_news()

if not news:
    print("No news available. Check API key.")
else:
    for article in news:
        print(article["title"])
        print(article["url"])
        print("------")
