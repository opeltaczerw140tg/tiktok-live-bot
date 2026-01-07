class CommentSender:
    """
    Sends comments to LIVE chat (experimental).
    """

    def send(self, message: str):
        print(f"[chat] Sent comment: {message}")
