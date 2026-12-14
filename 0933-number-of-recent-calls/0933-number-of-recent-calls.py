class RecentCounter:
    def __init__(self):
        self.q = []
        self.head = 0

    def ping(self, t: int) -> int:
        q = self.q
        q.append(t)

        head = self.head
        limit = t - 3000

        while q[head] < limit:
            head += 1

        self.head = head
        return len(q) - head