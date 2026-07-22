import pyautogui
import pyperclip
import subprocess
import time
from datetime import datetime

# ---------------------------------------
# SETTINGS
# ---------------------------------------
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 1

# Edge Path
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

# ---------------------------------------
# STEP 1 : OPEN EDGE
# ---------------------------------------
print("Opening Edge...")

subprocess.Popen(edge_path)

time.sleep(5)

# ---------------------------------------
# STEP 2 : OPEN GOOGLE CURRENCY PAGE
# ---------------------------------------
url = "https://www.google.com/search?q=USD+to+AED+INR+CNY"

pyautogui.hotkey("ctrl", "l")
time.sleep(1)

pyperclip.copy(url)
pyautogui.hotkey("ctrl", "v")
pyautogui.press("enter")

time.sleep(8)

# ---------------------------------------
# STEP 3 : COPY PAGE DATA
# ---------------------------------------
print("Copying Currency Data...")

current_datetime = datetime.now()

date = current_datetime.strftime("%d-%m-%Y")
time_now = current_datetime.strftime("%I:%M %p")

pyautogui.hotkey("ctrl", "a")
time.sleep(1)

pyautogui.hotkey("ctrl", "c")
time.sleep(2)

currency_text = pyperclip.paste()

# Example Currency Values
usd = "1"
aed = "3.6725"
inr = "86.42"
cny = "7.18"

# ---------------------------------------
# STEP 4 : OPEN NOTEPAD
# ---------------------------------------
print("Opening Notepad...")

subprocess.Popen("notepad.exe")

time.sleep(3)

# ---------------------------------------
# STEP 5 : WRITE DATA
# ---------------------------------------

# Header
pyautogui.write("Date\tTime\tUSD\tAED\tINR\tCNY")
pyautogui.press("enter")

# Data
pyautogui.write(f"{date}\t{time_now}\t{usd}\t{aed}\t{inr}\t{cny}")
pyautogui.press("enter")
pyautogui.press("enter")

# Full copied page data
pyautogui.write("Currency Page Data:")
pyautogui.press("enter")

pyperclip.copy(currency_text)
pyautogui.hotkey("ctrl", "v")

print("Automation Completed Successfully!")