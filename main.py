
import requests
import smtplib
import datetime as dt



#usermail and pasword
USER="YOUR_EMAIL@gmail.com"
PASS="YOUR_APP_PASSWOR"


#forming connection
connection=smtplib.SMTP("smtp.gmail.com")
connection.starttls()
connection.login(user=USER,password=PASS)



#getting current  time
datetime=dt.datetime.now(dt.timezone.utc)
today_hour=datetime.hour
today_minute=datetime.minute
parameter={
    "lat":13.5631658,
    "lng":80.0199452,
    "formatted":0
}
print(f"current location latitide={parameter["lat"]} , longitude={parameter["lng"]}")
response=requests.get(url="https://api.sunrise-sunset.org/json?lat=36.7201600&lng=-4.4203400&date=today",params=parameter)
response.raise_for_status()
data=response.json()
sunrise=data["results"]["sunrise"]
sunset=data["results"]["sunset"]


#   ISI CURRENT LOCATION
location=requests.get(url="http://api.open-notify.org/iss-now.json")
satlocation=location.json()
latitude=float(satlocation["iss_position"]["latitude"])
longitude=float(satlocation["iss_position"]["longitude"])

print(f"satellite location latitude={latitude} , longitude={longitude}")

#sunrise time
sunrise_hour=(((sunrise.split("T"))[1].split("+"))[0].split(":"))
#sunset_time
sunset_hour=(((sunset.split("T"))[1].split("+"))[0].split(":"))


if today_hour>=int(sunset_hour[0]) or today_hour<=int(sunrise_hour[0]):
    if abs((latitude)-(parameter["lat"]))<5.00 and abs((longitude)-(parameter["lng"]))<5.00:
        print("u can see the isi satellite ")
        try:
            connection = smtplib.SMTP("smtp.gmail.com")
            connection.starttls()
            connection.login(user=USER, password=PASS)
            connection.sendmail(from_addr=USER,
                                to_addrs="hadilbasha1@gmail.com",
                                msg="SUBJECT : ISI SATELLITE\n\nlook up ISI SATELLITE is above ur head"
                                )

        except Exception as e:
            print("Eror sending email")

    else:
        print("the satellite is very far")

else:
    print("its morning u cannot see the satellite")








