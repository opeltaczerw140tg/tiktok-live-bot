class ViewerMetrics:
    """
    Stores viewer-related metrics.
    """

    def __init__(self):
        self.history = []

    def record(self, count: int):
        self.history.append(count)

    def average(self):
        if not self.history:
            return 0
        return sum(self.history) / len(self.history)
