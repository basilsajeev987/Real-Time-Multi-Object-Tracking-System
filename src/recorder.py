import cv2


class VideoRecorder:

    def __init__(self,
                 path,
                 width,
                 height,
                 fps):

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        self.writer = cv2.VideoWriter(
            path,
            fourcc,
            fps,
            (width, height)
        )

    def write(self, frame):

        self.writer.write(frame)

    def release(self):

        self.writer.release()