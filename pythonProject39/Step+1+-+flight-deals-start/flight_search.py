import os
import requests
from dotenv import load_dotenv
from pprint import pprint

load_dotenv()
FLIGHT_END_POINT = "https://serpapi.com/search.json?engine=google_flights"

class FlightSearch:
    def __init__(self):
        self.api_key = os.environ.get("SERPAPI_KEY")

    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time):
        params = {
            "engine": "google_flights",
            "departure_id": origin_city_code,
            "arrival_id": destination_city_code,
            "outbound_date": from_time,
            "return_date": to_time,
            "type": "1",
            "adults": "1",
            "currency": "GBP",
            "api_key": self.api_key,
        }
        flight_response = requests.get(FLIGHT_END_POINT, params=params)
        flight_data = flight_response.json()
        pprint(flight_data)
        return flight_data

