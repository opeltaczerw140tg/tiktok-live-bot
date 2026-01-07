class DiscordNotifier:
    """
    Sends notifications to Discord.
    """

    def notify(self, message: str):
        print(f"[discord] Notification sent: {message}")
