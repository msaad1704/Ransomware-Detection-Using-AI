import time
import random
from turtle import pd
import numpy as np
import math
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from ransomware_detector import detect_ransomware

file_events = []

def record_event():
    file_events.append(time.time())

def calculate_entropy(file_path):

    try:
        with open(file_path, "rb") as f:
            data = f.read()

        if len(data) == 0:
            return 0

        byte_counts = np.bincount(np.frombuffer(data, dtype=np.uint8), minlength=256)

        probabilities = byte_counts / len(data)

        entropy = -sum(p * math.log2(p) for p in probabilities if p > 0)

        return entropy

    except:
        return 0


class RansomwareMonitor(FileSystemEventHandler):

    def on_created(self, event):
        print("File created:", event.src_path)
        record_event()
        entropy = calculate_entropy(event.src_path)

        print("File entropy:", entropy)

        if entropy > 7:
             print("⚠ high entropy detected (possible encryption)")
             run_detection()
        else:
            print("System safe") 

    def on_modified(self, event):
        print("File modified:", event.src_path)
        record_event()

        entropy = calculate_entropy(event.src_path)

        print("File entropy:", entropy)

        if entropy > 7:
             print("⚠ high entropy detected (possible encryption)")
             run_detection()
        else:
            print("System safe")     

    def on_deleted(self, event):
        print("File deleted:", event.src_path)
        run_detection()

def check_behavior():

    current_time = time.time()

    recent_events = [t for t in file_events if current_time - t < 10]

    if len(recent_events) > 10:
        return True

    return False


def run_detection():
    import pandas as pd

    data = pd.read_csv("dataset1.csv")

    ransomware_sample = data[data["type_label"] == 1].iloc[0]

    sample = ransomware_sample.drop(
         ["sample_id","sample_type","family_label","type_label"]
        ).tolist()

    detect_ransomware(sample)

    #import joblib
   # if check_behavior():

     #   print("⚠ Suspicious file activity detected")

      #  features = joblib.load("feature_list.pkl")
#
      #  sample = [random.random() for _ in range(len(features))]

     #   detect_ransomware(sample)

   # else:
     #   print("System safe")



if __name__ == "__main__":

    path = "monitored_folder"

    observer = Observer()
    observer.schedule(RansomwareMonitor(), path, recursive=True)

    observer.start()

    print("Monitoring started...")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()

    observer.join()
