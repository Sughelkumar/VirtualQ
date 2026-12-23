import os
import requests

TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
AVAILABILITY_URL = os.environ["AVAILABILITY_URL"]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


def send_telegram_alert(message: str):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    res = requests.post(url, json=payload, timeout=10)
    res.raise_for_status()


def check_slots():
    res = requests.get(AVAILABILITY_URL, headers=HEADERS, timeout=15)
    if res.status_code != 200:
        print(f"Unexpected status code: {res.status_code}")
        return

    data = res.json()

    if data.get("errMsg"):
        print(f"API returned error: {data['errMsg']}")
        return

    slots = data.get("darshanSlots", [])

    if slots:
        msg = (
            f"Sabarimala Virtual-Q Slot Available!\n"
            f"Found {len(slots)} slot(s).\n"
            f"Book now: https://sabarimalaonline.org"
        )
        send_telegram_alert(msg)
        print("Alert sent:", slots)
    else:
        print("No slots available yet (darshanSlots is empty).")


if __name__ == "__main__":
    check_slots()
