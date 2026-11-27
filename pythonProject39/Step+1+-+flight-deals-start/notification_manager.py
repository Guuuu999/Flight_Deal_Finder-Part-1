from twilio.rest import Client

TWILIO_SID = "ACefb8ff21992d2206910ec4e272392f4f"
TWILIO_AUTHO_TOKEN = "5ffb34e06f667594e6f9b8e5a1ced594"

class NotificationManager:
   def __init__(self):
       self.client = Client(TWILIO_SID, TWILIO_AUTHO_TOKEN)


   def send_sms(self, message_body):
       message = self.client.messages.create(
           body="sms_event_notifications",
           from_="+17372583478",
           to="+16462885909",
       )
       print(message.body)