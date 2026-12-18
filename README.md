# Performance Attribution in Excel (Brinson-Fachler)

**Did your portfolio win by skill or by luck?** This template answers that. It splits your out- or under-performance against a benchmark into three parts, so you can see exactly where every bit of return came from.

> A **PatternMinds Projects** build, from the Doctor Prof reels. Comment **ATTRIBUTION** on the video and you'll be sent here.

## What's inside

| File | What it is |
|---|---|
| [`performance_attribution.xlsx`](performance_attribution.xlsx) | A ready-to-use Excel / Google Sheets template with live formulas |
| [`attribution.py`](attribution.py) | The same model in Python |
| [`example_data.csv`](example_data.csv) | The example data used in the video |

**Quick start:** download `performance_attribution.xlsx`, type your numbers into the yellow cells, and read the green cells.

## The idea in one minute

Your portfolio beat the benchmark. That outperformance comes from two decisions:

1. **Allocation:** did you put more money in the sectors that did well?
2. **Selection:** inside each sector, did you pick better stocks than the benchmark?

A third piece, **interaction**, is the overlap between the two decisions.

## The formulas

For each sector *i*:

- $w_{p,i}$ is your weight in that sector and $w_{b,i}$ is the benchmark's weight.
- $R_{p,i}$ is your return in that sector and $R_{b,i}$ is the benchmark's return.
- $R_b = \sum_i w_{b,i} R_{b,i}$ is the total benchmark return.

$$\text{Allocation}_i = (w_{p,i} - w_{b,i})\,(R_{b,i} - R_b)$$

$$\text{Selection}_i = w_{b,i}\,(R_{p,i} - R_{b,i})$$

$$\text{Interaction}_i = (w_{p,i} - w_{b,i})\,(R_{p,i} - R_{b,i})$$

The effects always add up to your excess return:

$$\sum_i (\text{Allocation}_i + \text{Selection}_i + \text{Interaction}_i) = R_p - R_b$$

## Build it yourself in Excel

**1. Set up the columns.** Column A is Sector, B is Portfolio weight, C is Benchmark weight, D is Portfolio return and E is Benchmark return. Use rows 2 to 4, one row per sector.

**2. Work out the total returns.**
```
J1  =SUMPRODUCT(B2:B4,D2:D4)      portfolio return
J2  =SUMPRODUCT(C2:C4,E2:E4)      benchmark return
J3  =J1-J2                        excess return
```

**3. Add the three effects** in row 2, then fill them down to row 4.
```
F2  =(B2-C2)*(E2-$J$2)            allocation
G2  =C2*(D2-E2)                   selection
H2  =(B2-C2)*(D2-E2)              interaction
```

**4. Prove it adds up.**
```
J4  =SUM(F2:H4)                   must equal J3
```

## Worked example (example data)

| Sector | Portfolio weight | Benchmark weight | Portfolio return | Benchmark return |
|---|---|---|---|---|
| Financials | 40% | 30% | 5% | 4% |
| Resources | 20% | 30% | −1% | −2% |
| Industrials | 40% | 40% | 5% | 6% |

**Results:** the portfolio returned **3.8%** and the benchmark returned **3.0%**, so the excess return is **+0.8%**.

| Sector | Allocation | Selection | Interaction | Total |
|---|---|---|---|---|
| Financials | +0.10% | +0.30% | +0.10% | +0.50% |
| Resources | +0.50% | +0.30% | −0.10% | +0.70% |
| Industrials | 0.00% | −0.40% | 0.00% | −0.40% |
| **Total** | **+0.60%** | **+0.20%** | **0.00%** | **+0.80%** |

**What this tells us:** most of the win came from **allocation**. The biggest single contribution was underweighting Resources while they fell. Stock picking added a little in Financials and Resources but cost us in Industrials.

## Use it with your own portfolio

1. Group your holdings into sectors, or use asset classes or regions instead.
2. Enter your weights and returns for one period, such as a month or a quarter.
3. Enter the benchmark's weights and returns for the same period. For the JSE, you can use the sector breakdown of an index such as the Top 40.
4. Check that both weight columns add up to 100%.

To add more sectors, insert rows inside the table so that the formula ranges grow with it.

## Python

```bash
pip install pandas
python attribution.py                 # runs the example
python attribution.py my_portfolio.csv
```

Your CSV needs these columns: `sector, portfolio_weight, benchmark_weight, portfolio_return, benchmark_return`. Write values as decimals, so 0.05 means 5%.

## Reference

Brinson, G. P., and Fachler, N. (1985). *Measuring Non-US Equity Portfolio Performance.* Journal of Portfolio Management.

---

**Brought to you by PatternMinds Projects / Doctor Prof.** This is an educational example using example data, and it is not financial advice. MIT licensed.
