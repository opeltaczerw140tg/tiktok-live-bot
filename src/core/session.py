import uuid

class Session:
    """
    Manages a runtime session.
    """

    def __init__(self):
        self.session_id = str(uuid.uuid4())

    def info(self):
        return {
            "session_id": self.session_id
        }
