def calculate_risk(savings, income, risk_comfort, goal):
    # Simple risk calculation based on inputs
    if risk_comfort == "Low":
        return "Low"
    elif risk_comfort == "Medium":
        return "Medium"
    elif risk_comfort == "High":
        return "High"
    else:
        return "Medium"  # default

def recommend_investment(risk):
    if risk == "Low":
        return "Fixed Deposits or Savings Account"
    elif risk == "Medium":
        return "Mutual Funds or Bonds"
    elif risk == "High":
        return "Stocks or Cryptocurrency"
    else:
        return "Consult a financial advisor"