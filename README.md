# Flight_Deal_Finder-Part-1
It reads my destination list and lowest-price targets from a Google Sheet. It then searches round-trip fares from tomorrow to six months out using SerpAPI's Google Flights engine, and picks the cheapest option for each city. If a fare beats the saved price, it updates the sheet and sends an SMS alert through Twilio.
