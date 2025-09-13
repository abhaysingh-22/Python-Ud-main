import threading
import time

def monitor_tea_temp():
    while True:
        print(f"Monitoring tea temperature...")
        time.sleep(2)

# Daemon thread example
# t = threading.Thread(target=monitor_tea_temp, daemon=True)
# t.start()
# print("Main program done")


# Non-daemon thread example
t = threading.Thread(target=monitor_tea_temp, daemon=False)  # or omit daemon parameter
t.start()
t.join()  # Wait for thread to complete
print("Main program done")