import time


class FPSCounter:

    def __init__(self):

        self.prev_time = time.time()
    def get_fps(self):

        now = time.time()

        fps = 1 / (now - self.prev)

        self.prev = now

        return int(fps)
    def update(self):
        current_time = time.time()

        fps = 1.0 / (current_time - self.prev_time)

        self.prev_time = current_time

        return int(fps)

