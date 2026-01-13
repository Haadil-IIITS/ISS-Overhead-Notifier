# ISS-Overhead-Notifier
# 🛰️ ISS Overhead Notifier

A Python automation tool that tracks the real-time position of the **International Space Station (ISS)**. It checks if the satellite is currently passing over your location and, if the sky is dark enough for visibility, sends an email notification telling you to look up!

## 📋 About The Project

Spotting the ISS is a rare event that requires two specific conditions:
1.  **Location:** The station must be directly overhead (or very close to your coordinates).
2.  **Visibility:** It must be night time at your location (so the station reflects sunlight against a dark sky).

This script automates the checking process by interacting with public APIs and performing coordinate math.

### Built With
* [Python 3.x](https://www.python.org/)
* [Requests Library](https://pypi.org/project/requests/) (API handling)
* [smtplib](https://docs.python.org/3/library/smtplib.html) (Email automation)
* **APIs:** Open Notify (ISS Position) & Sunrise-Sunset.org

---

## ⚙️ How It Works

1.  **ISS Location:** Fetches the current Latitude and Longitude of the ISS from `open-notify.org`.
2.  **Sun Data:** Fetches Sunrise and Sunset times for the user's specific location (e.g., Sri City) from `sunrise-sunset.org` (handling UTC time zones correctly).
3.  **Coordinate Comparison:** Calculates the difference between the user's position and the ISS position.
    * *Threshold:* If the difference is `< 5.0` degrees, the ISS is considered "overhead."
4.  **Time Check:** Checks if the current time is after sunset or before sunrise.
5.  **Notification:** If **both** conditions (Overhead + Dark) are met, it sends an email alert via Gmail SMTP.

---

## 🚀 Getting Started

If the ISS is overhead and it's night: You will receive an email titled "ISI SATELLITE".

If not: The console will print the status (e.g., "It is dark, but the satellite is too far").


🔮 Future Improvements
Automation: Set the script to run automatically in the background (using time.sleep(60) loop) to check every minute.

Cron Job: Deploy the script to a cloud server (like PythonAnywhere) to run daily.

SMS Alerts: Integrate Twilio to send SMS instead of Email.

🤝 Contributing
Contributions are welcome! Feel free to open issues or submit pull requests.
