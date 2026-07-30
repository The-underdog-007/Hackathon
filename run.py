import subprocess
import time
import webbrowser
import os
import signal

backend = subprocess.Popen([
    "python",
    "-m",
    "uvicorn",
    "backend.app:app",
    "--reload"
])

print("Starting backend...")
time.sleep(2)

frontend_path = os.path.abspath("frontend/index.html")
webbrowser.open(f"file://{frontend_path}")

print("Prism AI is running!")
print("Close this window or press Ctrl+C to stop the backend.")

try:
    backend.wait()
except KeyboardInterrupt:
    print("\nStopping backend...")
    backend.send_signal(signal.CTRL_BREAK_EVENT if os.name == "nt" else signal.SIGTERM)
    backend.wait()