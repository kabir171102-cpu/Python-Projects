import time
from plyer import notification

def water_reminder():
    while True:
        notification.notify(
            title = "Water Drinking Reminder",
            message = "Time to Sip some Water KABIR....!",
            timeout = 10
        )

        time.sleep(3600)  # Remind every hour.

        
water_reminder()