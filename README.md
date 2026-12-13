# Personal Inflation Calculator (South Africa)

A small web app that shows how fast *your own* costs are rising. You enter what you spend each month on food, transport, electricity and rent, and the app calculates a personal inflation rate and compares it with the official headline rate from Statistics South Africa.

## Why this exists

Headline CPI is an average across all households. A student who spends most of their money on rent and food, and little on transport, faces a different rate of inflation from the average household. This tool makes that gap visible, for South Africa nationally and for the Western Cape.

## How it works

1. You enter your monthly spending in four categories (or start from a preset: budget student or comfortable student).
2. Each amount becomes a weight, equal to its share of your total spending.
3. Each category's year-on-year price change comes from official Stats SA CPI indices (September 2026 compared with September 2025).
4. Your personal inflation rate is the weighted average of those price changes, shown next to the official headline rate, with a chart of which categories drive your number.
5. An allowance check compares what you received a year ago with what you receive now. It shows the change in your buying power and how many rand a month you are ahead or short.

## Example (September 2026)

| Profile | National | Official headline | Western Cape | Official headline |
|---|---|---|---|---|
| Budget student | 3.6% | 4.5% | 5.6% | 5.5% |
| Comfortable student | 3.9% | 4.5% | 5.9% | 5.5% |

Using national rates, both students look better off than the average household. Using Western Cape rates, both are slightly worse off. Rent is the main reason: it rose faster in the province than nationally, and it is the largest share of a student's spending. The spending profiles are illustrative estimates, not survey data.

## Data

Statistics South Africa, Consumer Price Index (P0141), CPI(COICOP) from January 2008, indices with December 2024 = 100. Year-on-year change = index in September 2026 divided by index in September 2025, minus 1. The calculation was checked against Stats SA's published headline, transport, food and housing-and-utilities rates.

## Limitations

- Western Cape rates cover the whole province, not Cape Town alone, and are based on a smaller sample.
- Rent uses the general "actual rentals for housing" index, not student accommodation specifically.
- Electricity uses the "electricity, gas and other fuels" index. Students in residence may pay no separate electricity bill.
- The app uses one month of data (September 2026) and does not forecast.

## Run it locally

```
pip install -r requirements.txt
streamlit run app.py
```

## Built with

Python, pandas and Streamlit.

## Next steps

- Tanzania version using National Bureau of Statistics CPI data
- Chart of personal inflation over time
- Optional savings check for students who save
