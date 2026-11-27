import requests_cache
from pprint import pprint
from data_manager import DataManager
from datetime import datetime, timedelta
from flight_search import FlightSearch
from flight_data import find_cheapest_flight
from notification_manager import NotificationManager

requests_cache.install_cache(
    "flight_cache",
    urls_expire_after={
        "*.sheety.co*": requests_cache.DO_NOT_CACHE,
        "*": 3600,
    }
)

today = datetime.now()
tomorrow = today + timedelta(days=1)
six_months_later = tomorrow + timedelta(days=180)


SERPAPI_KEY = "2648ebb67b572bff589306e20b60c6ffc0afe69868e0ea952841858b27e8c14b"
SHEET_ENDPOINT = "https://api.sheety.co/de6abdad0fbdc72d1c560955e7910070/copyOfFlightDeals/prices"
# sheety_authrorization_header = Authorization: Basic R3U6R3lsMTk5MzExMDQu

manage_data = DataManager()
sheet_data = manage_data.get_destination_data()
pprint(sheet_data)

flight_search = FlightSearch()
ORIGIN_CITY_IATA = "LHR"

notification_manager = NotificationManager()

for destination in sheet_data:
    pprint(f"Getting flights for {destination['city']}...")
    flights = flight_search.check_flights(
        ORIGIN_CITY_IATA,
        destination["iataCode"],
        from_time=tomorrow.strftime("%Y-%m-%d"),
        to_time=six_months_later.strftime("%Y-%m-%d")
)

# flight_data = flight_search.check_flights("LHR", "CDG", tomorrow.strftime("%Y-%m-%d"), six_months_later.strftime("%Y-%m-%d"))
# print(flight_data)

    cheapest_flight = find_cheapest_flight(flights, return_date=six_months_later.strftime("%Y-%m-%d"))
    pprint(f"{destination['city']}: GBP {cheapest_flight.price}")

    if cheapest_flight.price != "N/A" and cheapest_flight.price < destination["lowestPrice"]:
        pprint(f"Lower price flight found to {destination['city']}!")
        manage_data.update_lowest_price(destination["id"], cheapest_flight.price)
        notification_manager.send_sms(
            message_body=f"Low price alert! Only GBP {cheapest_flight.price} to fly "
                         f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
                         f"on {cheapest_flight.out_date} until {cheapest_flight.return_date}."
        )