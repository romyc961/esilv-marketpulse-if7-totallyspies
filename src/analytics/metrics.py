def index_by_date(rows):
    """Turn a list of rows into a dict {date: row}."""
    return {row["date"]: row for row in rows}


def align_series(*series):
    """Keep only the dates present in every series, sorted by date."""
    indexed = [index_by_date(rows) for rows in series]
    common_dates = sorted(set.intersection(*(set(i) for i in indexed)))
    return [[i[date] for date in common_dates] for i in indexed]


def calculate_period_return(rows):
    """Return of the period in percent: (last close / first close - 1) * 100."""
    if len(rows) < 2:
        raise ValueError("At least two observations are needed")
    first = rows[0]["close"]
    last = rows[-1]["close"]
    return (last / first - 1) * 100


def calculate_base_100(rows):
    """Rebase the closes so that the first day is worth 100."""
    first = rows[0]["close"]
    return [row["close"] / first * 100 for row in rows]


def calculate_relative_performance(instrument_rows, benchmark_rows):
    """Gap versus the benchmark, in percentage points."""
    return calculate_period_return(instrument_rows) - calculate_period_return(
        benchmark_rows
    )


def calculate_daily_returns(rows):
    """Return between consecutive observations, in percent."""
    returns = []
    for i in range(1, len(rows)):
        previous = rows[i - 1]["close"]
        current = rows[i]["close"]
        returns.append((current / previous - 1) * 100)
    return returns
