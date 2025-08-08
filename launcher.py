import subprocess
import threading
import time
import webview

def run_streamlit():
    subprocess.Popen(["streamlit", "run", "chatbot_app.py"])

# Start Streamlit server in a background thread
threading.Thread(target=run_streamlit, daemon=True).start()

# Wait for Streamlit to start
time.sleep(3)

# Open a desktop window to show the app
webview.create_window("APEX Chatbot", "http://localhost:8501", width=420, height=750, resizable=False)
webview.start()
