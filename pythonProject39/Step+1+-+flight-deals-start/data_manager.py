import requests
import os
from pprint import pprint
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

load_dotenv()

SHEET_ENDPOINT = "https://api.sheety.co/de6abdad0fbdc72d1c560955e7910070/copyOfFlightDeals/prices"

class DataManager:
    def __init__(self):
        self.user = os.environ.get("sheety_user")
        self.pwd = os.environ.get("sheety_pwd")
        self._authorization = HTTPBasicAuth(self.user, self.pwd)
        self.destination_data = {}

    def get_destination_data(self):
        sheet_response = requests.get(SHEET_ENDPOINT, auth=self._authorization)
        self.destination_data = sheet_response.json()["prices"]
        return self.destination_data

    def update_lowest_price(self, row_id, new_price):
        new_data = {
            "price": {
                "lowestPrice": new_price
            }
        }

        requests.put(
            f"{SHEET_ENDPOINT}/{row_id}",
            json=new_data,
            auth=self._authorization
        )





