THRESHOLD = 5

failed_attempts = 7

if failed_attempts > THRESHOLD:
    print("ALERT: Possible brute-force attack detected!")