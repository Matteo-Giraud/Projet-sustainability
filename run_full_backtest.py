import pandas as pd

from build_investment_set import build_investment_set_for_year
from estimate_moments import estimate_moments_for_year
from minimum_variance_portfolio import solve_minimum_variance_portfolio
from benchmark_value_weighted import build_value_weighted_weights_for_year
from backtest import backtest_buy_and_hold_one_year


def run_backtest(
    returns_monthly,
    market_value_monthly,
    co2_scope1_yearly,
    start_year=2013,
    end_year=2024
):

    mv_all_returns = []
    vw_all_returns = []

    for year in range(start_year, end_year + 1):

        print(f"\nProcessing year {year}")

        investment_set = build_investment_set_for_year(
            returns_monthly=returns_monthly,
            co2_scope1_yearly=co2_scope1_yearly,
            year=year
        )

        mu, sigma, returns_matrix = estimate_moments_for_year(
            returns_monthly=returns_monthly,
            investment_set=investment_set,
            year=year
        )

        mv_weights = solve_minimum_variance_portfolio(sigma)

        vw_weights = build_value_weighted_weights_for_year(
            market_value_monthly=market_value_monthly,
            investment_set=investment_set,
            year=year
        )

        mv_returns = backtest_buy_and_hold_one_year(
            weights=mv_weights,
            returns_monthly=returns_monthly,
            year=year + 1
        )

        vw_returns = backtest_buy_and_hold_one_year(
            weights=vw_weights,
            returns_monthly=returns_monthly,
            year=year + 1
        )

        mv_all_returns.append(mv_returns)
        vw_all_returns.append(vw_returns)

    mv_all_returns = pd.concat(mv_all_returns)
    vw_all_returns = pd.concat(vw_all_returns)

    return mv_all_returns, vw_all_returns