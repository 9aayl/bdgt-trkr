import gspread
import pandas as pd
from google.oauth2.service_account import Credentials
from config import SERVICE_ACCOUNT_FILE

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

def connect_to_sheet(sheet_name="financials", worksheet_name="transactions"):
    creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes = SCOPES)
    client = gspread.authorize(creds)
    sheet = client.open(sheet_name).worksheet(worksheet_name)
    return sheet

def get_sheet_data(sheet_name="financials", worksheet_name="expenses"):
    sheet = connect_to_sheet(sheet_name, worksheet_name)
    data = sheet.get_all_records()
    df = pd.DataFrame(data)
    return df

def add_entry(date, category, amount, notes="", sheet_name="financials", worksheet_name="expenses"):
    sheet = connect_to_sheet(sheet_name)
    sheet.append_row([date, category, amount, notes])
    print(f"Added entry: {date}, {category}, {amount}, {notes}")