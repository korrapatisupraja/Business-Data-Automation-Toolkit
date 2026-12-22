
import pandas as pd


# Read CSV file
def load_data(file_path):
    return pd.read_csv(file_path)


# Read JSON file
def load_json(file_path):
    return pd.read_json(file_path)


# Clean and validate customer data
def clean_data(data):

    # Remove duplicate records
    data = data.drop_duplicates()

    # Check invalid records
    invalid_data = data[
        data["Customer_ID"].isnull()
        | data["Name"].isnull()
        | data["Age"].isnull()
        | data["Salary"].isnull()
        | (data["Age"] <= 0)
        | (data["Salary"] < 0)
    ]

    # Get valid records
    valid_data = data.drop(invalid_data.index)

    return valid_data, invalid_data


# Generate reports
def save_reports(valid_data, invalid_data):

    valid_data.to_csv(
        "reports/valid_customers.csv",
        index=False
    )

    invalid_data.to_csv(
        "reports/invalid_customers.csv",
        index=False
    )
