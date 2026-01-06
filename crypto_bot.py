import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
NTFY_TOPIC = os.getenv("NTFY_TOPIC")

# --- CONFIGURATION ---
BASE_URL = "https://min-api.cryptocompare.com/data/price"
TARGET_PRICE = 93000
  # Set your target price here
# --- TOOL 1: Get the Price ---
def get_bitcoin_price():
    try:
        params = {"fsym": "BTC", "tsyms": "USD", "api_key": API_KEY}
        response = requests.get(BASE_URL, params=params)
        
        if response.status_code == 200:
            data = response.json()
            return data["USD"]
        else:
            print(f"API Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"Network Error: {e}")
        return None

# --- TOOL 2: Send the Alert ---
def send_alert(price):
    url = f"https://ntfy.sh/{NTFY_TOPIC}"
    message = f"🚨 BTC is LOW! Current price: ${price}"
    requests.post(url, data=message)
    print(">>> Notification Sent!")

# --- THE MAIN LOOP ---
print("Starting Bot... (Ctrl+C to stop)")

while True:
    # 1. Get the data
    current_price = get_bitcoin_price()
    
    if current_price is not None:
        # 2. Print status
        timestamp = time.strftime("%H:%M:%S")
        print(f"[{timestamp}] Bitcoin: ${current_price}")
        
        # 3. Check logic
        if current_price < TARGET_PRICE:
            send_alert(current_price)
        else:
            print("... holding ...")
            
    # 4. Sleep
    time.sleep(60)