import datetime

import pandas as pd


def format_report_date(value):
    if pd.isna(value):
        return value

    if isinstance(value, (datetime.date, datetime.datetime)):
        parsed_date = value
    else:
        parsed_date = datetime.date.fromisoformat(str(value)[:10])

    return f"{parsed_date.day:02d}-{parsed_date.month:02d}-{parsed_date.year:04d}"
