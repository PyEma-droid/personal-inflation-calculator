import pandas as pd

df = pd.read_excel("data/cpi.xlsx")

def yoy(code):
    row = df[df["H03"] == code].iloc[0]
    return row["MO092026"] / row["MO092025"] - 1

categories = {
    "Headline": ("CPS00000", "CPA00000"),
    "Food": ("CPS01100", "CPA01100"),
    "Transport": ("CPS07000", "CPA07000"),
    "Electricity": ("CPS04500", "CPA04500"),
    "Rent": ("CPS04100", "CPA04100"),
}

print(f"{'Category':<12}{'National':>10}{'W. Cape':>10}")
for name, (national, wcape) in categories.items():
    print(f"{name:<12}{yoy(national):>10.1%}{yoy(wcape):>10.1%}")

profiles = {
    "Budget": {"Food": 1700, "Transport": 200, "Electricity": 300, "Rent": 7500},
    "Comfortable": {"Food": 4000, "Transport": 1500, "Electricity": 550, "Rent": 15000},
}

def personal_inflation(spend, region):
    total = sum(spend.values())
    result = 0
    for name, amount in spend.items():
        code = categories[name][region]
        result += (amount / total) * yoy(code)
    return result

print()
print(f"{'Profile':<14}{'National':>10}{'W. Cape':>10}")
for pname, spend in profiles.items():
    print(f"{pname:<14}{personal_inflation(spend, 0):>10.1%}{personal_inflation(spend, 1):>10.1%}")
print(f"{'Headline':<14}{yoy('CPS00000'):>10.1%}{yoy('CPA00000'):>10.1%}")