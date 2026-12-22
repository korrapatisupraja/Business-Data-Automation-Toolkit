
import pandas as pd
import sys
from pathlib import Path

# Add src folder to Python path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from data_processor import clean_data


# Test 1: Check customer data
def test_customer_data():
    data = pd.read_csv("data/customers.csv")
    assert len(data) == 6


# Test 2: Check duplicate records
def test_duplicate_records():
    data = pd.read_csv("data/customers.csv")
    cleaned_data = data.drop_duplicates()
    assert len(cleaned_data) == 5


# Test 3: Check missing values
def test_missing_values():
    data = pd.read_csv("data/customers.csv")

    missing_values = data.isnull().sum()

    assert missing_values["Name"] == 1
    assert missing_values["Age"] == 1


# Test 4: Check negative age
def test_negative_age():
    data = pd.DataFrame({
        "Customer_ID": [101, 102],
        "Name": ["Ravi", "Priya"],
        "Age": [-5, 25],
        "Salary": [25000, 30000]
    })

    valid_data, invalid_data = clean_data(data)

    assert len(valid_data) == 1
    assert len(invalid_data) == 1


# Test 5: Check negative salary
def test_negative_salary():
    data = pd.DataFrame({
        "Customer_ID": [101, 102],
        "Name": ["Ravi", "Priya"],
        "Age": [25, 30],
        "Salary": [-1000, 30000]
    })

    valid_data, invalid_data = clean_data(data)

    assert len(valid_data) == 1
    assert len(invalid_data) == 1
