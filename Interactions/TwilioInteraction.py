from twilio.rest import Client
from inventory.SettingsManager import SettingsManager

secrets = SettingsManager("secrets.json", None)
account_sid = secrets.get("twilio_account_sid")
auth_token = secrets.get("twilio_auth_token")
client = Client(account_sid, auth_token)


def testwilio():
    message = client.messages.create(
      from_='+18559030639',
      body='Hello from Twilio',
      to='+17173311127'
    )

    print(message.sid)