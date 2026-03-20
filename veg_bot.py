import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

# Google Sheet connect
scope = ["https://spreadsheets.google.com/feeds",
         "https://www.googleapis.com/auth/drive"]

creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

sheet = client.open("Veg_Prices").sheet1

today = datetime.now().strftime("%Y-%m-%d")

# 🔥 API / Real data (simulate for now)
def get_prices():
    return {
        "Carrot": 520,
        "Beans": 610,
        "Tomato": 360,
        "Potato": 450
    }

data = get_prices()

for item, price in data.items():
    sheet.append_row([today, item, price])

print("Updated successfully!")