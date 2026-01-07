class ViewerManager:
    """
    Simulates and tracks viewer activity for testing purposes.
    """

    def __init__(self):
        self.viewers = 0

    def add_viewers(self, count: int):
        self.viewers += count
        print(f"[viewers] Added {count} viewers")

    def remove_viewers(self, count: int):
        self.viewers = max(0, self.viewers - count)
        print(f"[viewers] Removed {count} viewers")

    def total(self):
        return self.viewers
