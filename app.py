import streamlit as st
import pandas as pd

st.set_page_config(page_title="Personal inflation", page_icon="📈")

@st.cache_data
def load_data():
    return pd.read_excel("data/cpi.xlsx")
df = load_data()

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

presets = {
    "Budget student": {"Food": 1700, "Transport": 200, "Electricity": 300, "Rent": 7500},
    "Comfortable student": {"Food": 4000, "Transport": 1500, "Electricity": 550, "Rent": 15000},
    "My own": {"Food": 3000, "Transport": 600, "Electricity": 400, "Rent": 10000},
}

st.title("What's your inflation rate?")
st.write("Enter what you spend each month and compare your own inflation rate with the official headline rate (Stats SA, September 2026).")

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

    st.caption("Source: Statistics South Africa, CPI (P0141), September 2026, year-on-year. Rates are for all urban areas (National) or the Western Cape province.")