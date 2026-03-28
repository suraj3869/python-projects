import time
import schedule
from main import check_price

print("Automation started...")
schedule.every(10).seconds.do(check_price)

while True:
    schedule.run_pending()
    time.sleep(10)