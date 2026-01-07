class LiveStream:
    """
    Represents a TikTok LIVE stream session.
    """

    def __init__(self, client):
        self.client = client

    def start(self):
        if not self.client.connected:
            self.client.connect()
        print("[stream] LIVE stream started")

    def stop(self):
        self.client.disconnect()
        print("[stream] LIVE stream stopped")
