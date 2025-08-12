import cv2
import numpy as np
import time
import mss
from win32api import GetSystemMetrics

width = GetSystemMetrics(0)
height = GetSystemMetrics(1)
dim = (width, height)

f = cv2.VideoWriter_fourcc(*"mp4v")  
output = cv2.VideoWriter("test.mp4", f, 30.0, dim)

now_start_time = time.time()
dur = 10  
end_time = now_start_time + dur

with mss.mss() as sct:
    monitor = {"top": 0, "left": 0, "width": width, "height": height}
    while True:
        img = np.array(sct.grab(monitor))
        frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)  
        output.write(frame)

        if time.time() > end_time:
            break

output.release()
