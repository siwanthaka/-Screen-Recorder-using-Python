from flask import Flask, render_template
import cv2
import numpy as np
import mss
from win32api import GetSystemMetrics
import threading
import ctypes
import cv2
import time

app = Flask(__name__)

FPS = 30.0  
frame_time = 1.0 / FPS

user32 = ctypes.windll.user32
user32.SetProcessDPIAware() 
width = user32.GetSystemMetrics(0)
height = user32.GetSystemMetrics(1)
dim = (width, height)

f = cv2.VideoWriter_fourcc(*"mp4v")

output = None
recording = False

def record_screen():
    global output, recording
    with mss.mss() as sct:
        monitor = {"top": 0, "left": 0, "width": width, "height": height}
        while recording:
            start_time = time.time()
            img = np.array(sct.grab(monitor))
            frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            output.write(frame)
            
            elapsed = time.time() - start_time
            sleep_time = frame_time - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)
            
    output.release()


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/start")
def start_recording():
    global output, recording
    if recording:
        return "Already recording"
    output = cv2.VideoWriter("test.mp4", f, FPS, dim)
    recording = True
    threading.Thread(target=record_screen).start()
    return "Recording started"

@app.route("/stop")
def stop_recording():
    global recording
    if not recording:
        return "Not recording"
    recording = False
    return "Recording stopped"

if __name__ == "__main__":
    app.run(debug=True)

