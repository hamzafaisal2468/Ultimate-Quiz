
import time

class Timer:

    def __init__(self, seconds=15):
        self.seconds = seconds

    def start(self):
        start_time = time.time()

        while time.time() - start_time < self.seconds:
            remaining = self.seconds - int(time.time() - start_time)
            print(f"Time left: {remaining} seconds", end="\r")
            time.sleep(1)

        print("\nTime up!")

