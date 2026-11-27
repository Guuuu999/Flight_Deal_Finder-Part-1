from twilio.rest import Client

TWILIO_SID = "ACefb8ff21992d2***"
TWILIO_AUTHO_TOKEN = "5ffb34e06f6***"

class NotificationManager:
   def __init__(self):
       self.client = Client(TWILIO_SID, TWILIO_AUTHO_TOKEN)


   def send_sms(self, message_body):
       message = self.client.messages.create(
           body="sms_event_notifications",
           from_="111111",
           to="0000000",
       )
       print(message.body)
