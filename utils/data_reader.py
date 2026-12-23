
import json
from pathlib import Path

from openpyxl import load_workbook


PROJECT_ROOT = Path(__file__).resolve().parents[1]


# Read JSON data
def load_json_data():

    json_file = (
        PROJECT_ROOT
        / "test_data"
        / "login_data.json"
    )

    with open(json_file, "r", encoding="utf-8") as file:
        return json.load(file)


# Read Excel data
def load_excel_data():

    excel_file = (
        PROJECT_ROOT
        / "test_data"
        / "login_data.xlsx"
    )

    workbook = load_workbook(
        excel_file,
        read_only=True,
        data_only=True
    )

    try:

        sheet = workbook["LoginData"]

        rows = sheet.iter_rows(values_only=True)

        headers = next(rows)

        test_data = []

        for row in rows:

            if not row or row[0] is None:
                continue

            record = dict(zip(headers, row))

            record = {
                key: value if value is not None else ""
                for key, value in record.items()
            }

            test_data.append(record)

        return test_data

    finally:
        workbook.close()



import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = PROJECT_ROOT / "test_data" / "login_data.json"


def load_json_data():

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)
