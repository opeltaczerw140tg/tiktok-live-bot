from src.core.client import TikTokLiveClient

client = TikTokLiveClient("test_stream")
client.connect()
client.disconnect()
