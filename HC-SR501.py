import RPi.GPIO as GPIO
import time
from datetime import datetime

PIR_PIN = 17

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)

print("Warming up PIR (60s)...")
time.sleep(60)
print("Ready. Monitoring for motion...")
print("-" * 40)

try:
    while True:
        state = GPIO.input(PIR_PIN)
        ts = datetime.now().strftime("%H:%M:%S")
        if state:
            print(f"[{ts}] HIGH - motion detected")
        else:
            print(f"[{ts}] LOW")
        time.sleep(0.5)

except KeyboardInterrupt:
    print("\nStopped.")

finally:
    GPIO.cleanup()