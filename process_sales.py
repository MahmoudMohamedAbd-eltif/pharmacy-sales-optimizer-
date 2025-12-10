import pandas as pd
from typing import List


def validate_time_columns(df: pd.DataFrame, time_cols: List[str]):
    missing = [c for c in time_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing time columns: {missing}")


def process_sales(df: pd.DataFrame, time_cols: List[str], open_threshold=0.40, close_threshold=0.50, early_threshold=0.20) -> pd.DataFrame:
    """Process sales per-hour dataframe and return enriched dataframe.

    Args:
        df: Input DataFrame. First non-time column is assumed to be identifier/name.
        time_cols: List of column names that represent hours (strings like '06:00:00').
        open_threshold: fraction of peak to consider opening.
        close_threshold: fraction of peak to consider closing.
        early_threshold: fraction of peak for early-close detection.

    Returns:
        DataFrame with added columns: Peak Value, Peak Hour, Open Hour, Close Hour, Close Hour After 1AM, Can Close Early
    """
    df = df.copy()
    validate_time_columns(df, time_cols)

    # Ensure numeric and fill missing with 0
    df[time_cols] = df[time_cols].apply(pd.to_numeric, errors='coerce').fillna(0)

    # Peak value and hour
    peak_values = df[time_cols].max(axis=1)
    peak_hours = df[time_cols].idxmax(axis=1)
    df['Peak Value'] = peak_values
    df['Peak Hour'] = peak_hours

    # Open hour: first among morning hours meeting threshold
    morning = ["06:00:00", "07:00:00", "08:00:00"]

    def pick_open(row):
        thr = row['Peak Value'] * open_threshold
        for h in morning:
            if h in row.index and row[h] >= thr:
                return h
        return "08:00:00"

    df['Open Hour'] = df.apply(pick_open, axis=1)

    # Close hour: last hour >= close_threshold * peak
    close_hours = []
    for _, row in df.iterrows():
        thr = row['Peak Value'] * close_threshold
        satisfied = row[time_cols][row[time_cols] >= thr]
        close_hours.append(satisfied.index[-1] if len(satisfied) > 0 else None)
    df['Close Hour'] = close_hours

    # Close after 1AM: first hour between 02:00:00 and 23:00:00 with value < early_threshold * peak
    after_1 = [h for h in time_cols if "02:00:00" <= h <= "23:00:00"]
    close_after = []
    can_close = []
    for _, row in df.iterrows():
        thr = row['Peak Value'] * early_threshold
        weak = [h for h in after_1 if row[h] < thr]
        if weak:
            close_after.append(weak[0])
            can_close.append("Yes – Close Early")
        else:
            close_after.append("No Weak Hours")
            can_close.append("No")

    df['Close Hour After 1AM'] = close_after
    df['Can Close Early'] = can_close

    return df


def main(argv=None):
    import sys
    argv = argv or sys.argv
    input_file = "sales_per_hour (1).xlsx"
    if len(argv) > 1:
        input_file = argv[1]

    df = pd.read_excel(input_file)
    time_cols = list(df.columns[1:])
    out = process_sales(df, time_cols)
    out.to_excel("pharmacy_final_output.xlsx", index=False)
    print("Export done ✓")


if __name__ == "__main__":
    main()
