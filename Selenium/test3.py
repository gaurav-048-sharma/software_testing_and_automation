# pyrefly: ignore [missing-import]
from faker import Faker
from openpyxl import Workbook

fake_data = Faker()

# Create a new Excel workbook
wb = Workbook()
ws = wb.active
ws.title = "Fake Data"

# Write headers
ws.append(["Name", "Address", "email", "number"])

# Generate and write 10 rows of fake data
for _ in range(10):
    name = fake_data.name()
    address = fake_data.address()
    email = fake_data.email()
    number = fake_data.phone_number()
    ws.append([name, address,email, number])

# Save the workbook
file_name = "fake_data.xlsx"
wb.save(file_name)
print(f"Fake data saved to {file_name}")
