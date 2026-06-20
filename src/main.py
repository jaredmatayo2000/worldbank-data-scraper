from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_to_mongodb
from validation.validator import validate_data


def main():

    print("Extracting data...")

    raw_data = extract_data()

    print("Transforming data...")

    df = transform_data(raw_data)

    print("Validating data...")

    validate_data(df)

    print("Loading data into MongoDB...")

    load_to_mongodb(df)

    print("ETL Process Completed Successfully")


if __name__ == "__main__":
    main()