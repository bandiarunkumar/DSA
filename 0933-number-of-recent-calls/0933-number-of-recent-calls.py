
from collections import deque

class RecentCounter:

    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        q = self.q
        q.append(t)

        limit = t - 3000

        while q[0] < limit:
            q.popleft()

        return len(q)
