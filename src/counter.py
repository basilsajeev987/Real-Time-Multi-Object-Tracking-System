import supervision as sv


class ObjectCounter:

    def __init__(self):

        self.line_zone = sv.LineZone(
            start=sv.Point(200,400),
            end=sv.Point(1000,400)
        )

        self.annotator = sv.LineZoneAnnotator()

    def update(self, frame, detections):

        self.line_zone.trigger(detections)

        self.annotator.annotate(
            frame,
            self.line_zone
        )

        return frame