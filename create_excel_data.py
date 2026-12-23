
from pathlib import Path

from openpyxl import Workbook


# Create folder
data_folder = (
    Path(__file__).resolve().parent / "test_data"
)

data_folder.mkdir(
    parents=True,
    exist_ok=True
)

# Excel file path
file_path = data_folder / "login_data.xlsx"

# Create workbook
workbook = Workbook()

sheet = workbook.active
sheet.title = "LoginData"

# Headers
sheet.append([
    "test_case",
    "username",
    "password",
    "expected_message"
])

# Test records
sheet.append([
    "invalid_username",
    "wrong_user",
    "SuperSecretPassword!",
    "Your username is invalid!"
])

sheet.append([
    "invalid_password",
    "tomsmith",
    "wrong_password",
    "Your password is invalid!"
])

sheet.append([
    "empty_credentials",
    "",
    "",
    "Your username is invalid!"
])

# Save workbook
workbook.save(file_path)
workbook.close()

print("Excel created:", file_path)
