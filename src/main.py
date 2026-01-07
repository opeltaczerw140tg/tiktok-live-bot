from core.client import TikTokLiveClient
from core.stream import LiveStream
from viewers.viewer_manager import ViewerManager

def main():
    client = TikTokLiveClient(stream_id="example_stream")
    stream = LiveStream(client)
    viewers = ViewerManager()

    stream.start()
    viewers.add_viewers(10)

    print(f"Current viewers: {viewers.total()}")

    stream.stop()

if __name__ == "__main__":
    main()
