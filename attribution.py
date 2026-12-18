"""Brinson-Fachler performance attribution.

Usage:  python attribution.py [path_to_csv]
CSV columns: sector, portfolio_weight, benchmark_weight, portfolio_return, benchmark_return
(weights and returns as decimals, e.g. 0.05 = 5%)
"""
import sys
import pandas as pd


def attribution(df: pd.DataFrame) -> pd.DataFrame:
    rp = (df.portfolio_weight * df.portfolio_return).sum()
    rb = (df.benchmark_weight * df.benchmark_return).sum()
    out = df[["sector"]].copy()
    active_w = df.portfolio_weight - df.benchmark_weight
    out["allocation"] = active_w * (df.benchmark_return - rb)
    out["selection"] = df.benchmark_weight * (df.portfolio_return - df.benchmark_return)
    out["interaction"] = active_w * (df.portfolio_return - df.benchmark_return)
    out["total"] = out[["allocation", "selection", "interaction"]].sum(axis=1)
    excess = rp - rb
    assert abs(out["total"].sum() - excess) < 1e-12, "Effects do not sum to excess return"
    return out, rp, rb, excess


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "example_data.csv"
    df = pd.read_csv(path)
    table, rp, rb, excess = attribution(df)
    pct = lambda x: f"{x + 0.0:+.2%}"
    print(table.set_index("sector").map(pct).to_string())
    print("-" * 52)
    print(f"Totals      allocation {pct(table.allocation.sum())}  selection {pct(table.selection.sum())}  interaction {pct(table.interaction.sum())}")
    print(f"Portfolio {rp:.2%} | Benchmark {rb:.2%} | Excess {pct(excess)}  (check passed)")
