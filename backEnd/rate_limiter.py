from collections import defaultdict, deque
import time


class InMemoryRateLimiter:
    def __init__(self, limit_per_minute=30):
        self.limit_per_minute = limit_per_minute
        self.requests = defaultdict(deque)

    def allow(self, key: str) -> bool:
        now = time.time()
        window = 60
        queue = self.requests[key]

        while queue and now - queue[0] >= window:
            queue.popleft()

        if len(queue) >= self.limit_per_minute:
            return False

        queue.append(now)
        return True
