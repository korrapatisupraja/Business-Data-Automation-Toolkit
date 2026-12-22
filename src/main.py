
import logging
from pathlib import Path

from data_processor import load_data, clean_data, save_reports, load_json

BASE_DIR = Path(__file__).resolve().parent.parent

logging.basicConfig(
    filename=BASE_DIR / "logs" / "project.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    logging.info("Project started")

    data = load_data(BASE_DIR / "data" / "customers.csv")
    logging.info("Customer data loaded")

    valid_data, invalid_data = clean_data(data)
    logging.info("Data cleaning completed")

    save_reports(valid_data, invalid_data)
    logging.info("Reports generated successfully")

    print("Reports generated successfully!")
    print("Total Valid Records:", len(valid_data))
    print("Total Invalid Records:", len(invalid_data))

    json_data = load_json(BASE_DIR / "data" / "customers.json")

    print("\nJSON Data Loaded Successfully!")
    print(json_data)

    logging.info("JSON data loaded successfully")
    logging.info("Project completed")

except FileNotFoundError:
    print("Error: File not found!")
    logging.error("File not found")

except Exception:
    print("Something went wrong. Check the log file.")
    logging.exception("Unexpected error occurred")
