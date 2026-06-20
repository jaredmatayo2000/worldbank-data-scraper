import pandas as pd


def transform_data(data):

    combined = []

    combined.extend(data["web_data"])

    for record in data["api_data"]:

        combined.append({
            "country": record.get("country", {}).get("value"),
            "year": record.get("date"),
            "population": record.get("value")
        })

    df = pd.DataFrame(combined)

    df.columns = df.columns.str.lower()

    df.drop_duplicates(inplace=True)

    return df