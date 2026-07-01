import cv2

from detector import ObjectDetector
from tracker import ObjectTracker
from utils import draw_tracking
from fps import FPSCounter

def run_video(video_path):

    detector = ObjectDetector()

    tracker = ObjectTracker()
    fps_counter = FPSCounter()

    cap = cv2.VideoCapture(video_path)

    while True:

        success, frame = cap.read()

        if not success:
            break

        result = detector.detect(frame)

        detections = tracker.update(result)
        fps = fps_counter.update()
        cv2.putText(
    frame,
    f"FPS: {fps}",
    (20, 40),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0, 255, 0),
    2
)

        frame = draw_tracking(
            frame,
            detections,
            result.names
        )

        cv2.imshow(
            "Video Tracking",
            frame
        )

        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()

    cv2.destroyAllWindows()