import streamlit as st
import pandas as pd
import calendar
import datetime

st.set_page_config(page_title="Personal inflation", page_icon="📈")

@st.cache_data
def load_data():
    return pd.read_excel("data/cpi.xlsx")

df = load_data()

month_cols = [c for c in df.columns if isinstance(c, str) and c.startswith("MO") and len(c) == 8]
latest = max(month_cols, key=lambda c: (int(c[4:]), int(c[2:4])))
year_ago = "MO" + latest[2:4] + str(int(latest[4:]) - 1)
data_month = f"{calendar.month_name[int(latest[2:4])]} {latest[4:]}"
today = datetime.date.today()
months_old = (today.year - int(latest[4:])) * 12 + (today.month - int(latest[2:4]))

def yoy(code):
    row = df[df["H03"] == code].iloc[0]
    return row[latest] / row[year_ago] - 1

categories = {
    "Headline": ("CPS00000", "CPA00000"),
    "Food": ("CPS01100", "CPA01100"),
    "Transport": ("CPS07000", "CPA07000"),
    "Electricity": ("CPS04500", "CPA04500"),
    "Rent": ("CPS04100", "CPA04100"),
}

presets = {
    "Budget student": {"Food": 1700, "Transport": 200, "Electricity": 300, "Rent": 7500},
    "Comfortable student": {"Food": 4000, "Transport": 1500, "Electricity": 550, "Rent": 15000},
    "My own": {"Food": 3000, "Transport": 600, "Electricity": 400, "Rent": 10000},
}

st.title("What's your inflation rate?")
st.write(f"Enter what you spend each month and compare your own inflation rate with the official headline rate (Stats SA, {data_month}).")

if months_old >= 3:
    st.warning(f"This data may be out of date. The latest month in the data file is {data_month}, and newer figures are probably available from Stats SA.")

region_name = st.radio("Region", ["Western Cape", "National"], horizontal=True)
region = 1 if region_name == "Western Cape" else 0

preset = st.selectbox("Start from a preset", list(presets.keys()))

st.subheader("Your monthly spending (rand)")
spend = {}
for name in ["Food", "Transport", "Electricity", "Rent"]:
    spend[name] = st.number_input(
        name, min_value=0, step=100,
        value=presets[preset][name], key=f"{preset}-{name}",
    )

total = sum(spend.values())

if total == 0:
    st.warning("Enter at least one amount above zero.")
else:
    contributions = {}
    for name, amount in spend.items():
        code = categories[name][region]
        contributions[name] = (amount / total) * yoy(code) * 100

    mine = sum(contributions.values()) / 100
    headline = yoy(categories["Headline"][region])

    col1, col2 = st.columns(2)
    col1.metric("Your inflation", f"{mine:.1%}", f"{(mine - headline) * 100:+.1f} points vs headline", delta_color="inverse")
    col2.metric("Official headline", f"{headline:.1%}")

    st.subheader("What drives your number")
    chart = pd.DataFrame({"Percentage points": contributions})
    st.bar_chart(chart)

    st.subheader("Allowance check")
    st.write("Is the money you receive still buying what it did a year ago?")

    a1, a2 = st.columns(2)
    allowance_then = a1.number_input("Monthly allowance a year ago (rand)", min_value=0, step=100, value=10000)
    allowance_now = a2.number_input("Monthly allowance now (rand)", min_value=0, step=100, value=10300)

    if allowance_then == 0:
        st.info("Enter what you received a year ago to see the check.")
    else:
        nominal = allowance_now / allowance_then - 1
        real = (1 + nominal) / (1 + mine) - 1
        needed = allowance_then * (1 + mine)
        gap = allowance_now - needed

        b1, b2 = st.columns(2)
        b1.metric("Change in your allowance", f"{nominal:+.1%}")
        b2.metric("Change in buying power", f"{real:+.1%}", delta_color="off")

        if gap >= 0:
            st.success(f"Your allowance is keeping up. To buy what R{allowance_then:,.0f} bought a year ago you need about R{needed:,.0f} now, and you receive R{allowance_now:,.0f}, so you are R{gap:,.0f} a month ahead.")
        else:
            st.error(f"Your allowance is falling behind. To buy what R{allowance_then:,.0f} bought a year ago you need about R{needed:,.0f} now, but you receive R{allowance_now:,.0f}, so you are R{-gap:,.0f} a month short.")

    st.caption(f"Source: Statistics South Africa, CPI (P0141), {data_month}, year-on-year. Rates are for all urban areas (National) or the Western Cape province. The allowance check uses your personal inflation rate above.")
