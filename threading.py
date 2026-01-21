import threading
import time

def background_task():
    while True:
        print("Daemon thread running...")
        time.sleep(1)

# Create daemon thread
daemon_thread = threading.Thread(
    target=background_task,
    daemon=True
)

daemon_thread.start()

print("Main thread sleeping for 3 seconds...")
time.sleep(3)

print("Main thread exiting")
