import cv2
from collections import Counter


def count_objects(detections, names):

    counter = Counter()

    for cls in detections.class_id:

        counter[names[int(cls)]] += 1

    return counter

def draw_tracking(frame, detections, names):

    for i in range(len(detections.xyxy)):

        x1, y1, x2, y2 = detections.xyxy[i].astype(int)

        class_id = int(detections.class_id[i])

        tracker_id = detections.tracker_id[i]

        confidence = detections.confidence[i]

        label = f"{names[class_id]} ID:{tracker_id}"

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0,255,0),
            2
        )

        cv2.putText(
            frame,
            label,
            (x1,y1-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,0),
            2
        )

    return frame