from database.mongodb import collection


def load_to_mongodb(df):

    records = df.fillna("").to_dict("records")

    if records:
        collection.insert_many(records)

    print(f"{len(records)} records inserted")