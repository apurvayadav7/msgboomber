import pyautogui
import time

# Give yourself a few seconds to switch to the messenger app and click the text field
time.sleep(5) 

message = "Hello vabhav!"
count = 15 # Number of times to send the message

for i in range(count):
    pyautogui.typewrite(message)
    pyautogui.typewrite(str(i))
    pyautogui.press('enter')
    time.sleep(1) # Optional: add a delay between messages to prevent spamming

print(f"{count} messages sent.")
