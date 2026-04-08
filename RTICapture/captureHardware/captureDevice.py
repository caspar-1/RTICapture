

class CapatureBase:
    def __init__(self):
        self.device = None

    def connect(self):
        raise NotImplementedError("Subclasses must implement this method")
    
    def capture_image(self):
        raise NotImplementedError("Subclasses must implement this method")