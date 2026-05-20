# import requests
#
# response = requests.get(url="http://api.open-notify.org/iss-now.json")
# print(response.status_code)
# if response.status_code != 200:
#     print("Error")
# response.raise_for_status()
#
# data = response.json()["iss_position"]["longitude"]
# print(data)
#
# data = response.json()
#
# longitude = data["iss_position"]["longitude"]
# latitude = data["iss_position"]["latitude"]
#
# iss_position = (longitude, latitude)
#
# print(iss_position)

import requests
from datetime import datetime
import smtplib
import time

MY_EMAIL = "charan2002cse@gmail.com"
MY_PASSWORD = "pskzvoccytyfbblu"

MY_LAT = 20.593683
MY_LAN = 78.962883

def is_iss_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()


    iss_longitude = float(data["iss_position"]["longitude"])
    iss_latitude = float(data["iss_position"]["latitude"])

    if MY_LAT-5 <= iss_latitude <= MY_LAT+5 and MY_LAN-5 <= iss_longitude <= MY_LAN+5:
        return True

def is_night():
    parameters = {
        "lat": MY_LAT,
        "lan": MY_LAN,
        "formatted": 0,
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now().hour
    if time_now >= sunset or time_now <= sunrise:
        return True

while True:
    time.sleep(60)
    if is_iss_overhead() and is_night():
        connection = smtplib.SMTP("smtp.gmail.com", port=587)
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg="Subject:Look Up\n\nThe ISS is above in the sky."
            )



def get_stock_data():
    response = requests.get("https://www.alphavantage.co/query?"
                            "function=TIME_SERIES_INTRADAY&"
                            "symbol=IBM&"
                            "interval=5min&"
                            "outputsize=full&"
                            "apikey=demo")

    if response.status_code == 200:
        data = response.json()
        # print(data)
        last_refreshed = data["Meta Data"]["3. Last Refreshed"]
        price = data["Time Series (5min)"][last_refreshed]["1. open"]
        return price
    else:
        return None

price = get_stock_data()
symbol = "IBM"
if price is not None:
    print(f"{symbol}:{price}")
else:
    print("Failed to retrieve data.")




