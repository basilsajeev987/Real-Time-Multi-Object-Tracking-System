import supervision as sv


class ObjectTracker:

    def __init__(self):

        self.tracker = sv.ByteTrack()

    def update(self, results):

        detections = sv.Detections.from_ultralytics(results)

        detections = self.tracker.update_with_detections(
            detections
        )

        return detections