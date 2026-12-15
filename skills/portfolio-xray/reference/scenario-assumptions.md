# Rough scenario assumptions (fallback only)

Use these ONLY when you cannot find a sourced beta or a better estimate for a position.
They are rough rules of thumb based on how asset types behaved in past sell-offs
(e.g. 2000-02, 2008, 2020, 2022). They are NOT forecasts. Always label them "assumption" in the answer.
If you can find a better, sourced number (beta, past drawdown of that exact fund), use it and cite it.

## "Nasdaq-100 falls 20%"

| Category | Assumed move |
|---|---|
| Nasdaq-100 ETF / QQQ-type fund | -20% |
| US mega-cap tech (Apple, Microsoft, Nvidia, Alphabet, Amazon, Meta, Tesla, Broadcom) | -20% to -28% (use beta if found) |
| Semiconductor stocks | -25% to -30% |
| Broad S&P 500 ETF | -14% |
| MSCI World / All-World ETF | -12% |
| European / German stocks (DAX, Stoxx 600) | -10% |
| Emerging markets ETF | -12% |
| Defensive stocks (consumer staples, healthcare, utilities) | -5% to -8% |
| Banks / financials | -10% |
| Government bond ETF | 0% to +3% |
| Gold | 0% to +3% |
| Bitcoin / crypto | -25% to -35% |
| Cash | 0% |

## Four stress scenarios (used by /stress-test)

| Category | Recession | Rates up (+1 pp) | USD falls 10% (for a euro investor) | Tech crash (Nasdaq -30%) |
|---|---|---|---|---|
| Broad US stocks (S&P 500) | -25% | -10% | -10% currency effect + stock move ~0% | -20% |
| US big tech / growth | -30% | -15% | -10% currency effect | -30% to -40% |
| Semiconductors | -35% | -15% | -10% currency effect | -40% |
| European / German stocks | -25% | -8% | -3% (exporters hurt by strong euro) | -12% |
| World ETF (MSCI World) | -23% | -10% | about -7% (about 70% is USD) | -18% |
| Defensive (staples, healthcare, utilities) | -12% | -10% (utilities rate-sensitive) | currency effect if USD-listed | -5% |
| Banks / financials | -30% | 0% to +5% | currency effect if USD-listed | -10% |
| Real estate / REITs | -25% | -15% | currency effect if USD-listed | -8% |
| Energy / oil | -25% | -5% | currency effect if USD-listed | -8% |
| Government bonds | +5% | -6% (about 6-7 years duration) | currency effect if USD bonds | +3% |
| Gold | +5% | -5% | about 0% to -5% in euro | +2% |
| Bitcoin / crypto | -50% | -25% | about -5% in euro | -40% |
| Cash (euro) | 0% | 0% | 0% | 0% |
| Cash (USD) for a euro investor | 0% | 0% | -10% | 0% |

Notes:
- "USD falls 10%": for someone who measures in euro, everything priced in US dollars loses roughly 10% in
  euro terms, even if the price in dollars does not move. eToro shows values in USD, so also explain that in
  USD terms nothing changes. If the user's home currency is USD, say this scenario mostly does not affect them.
- If a position has a sourced beta, a simple estimate is: move = beta x broad market move of the scenario.
- Always round and show results as rough ranges or rounded numbers, never with false precision.
