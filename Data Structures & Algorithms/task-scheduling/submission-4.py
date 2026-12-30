from collections import Counter, deque
import heapq


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counts = Counter(tasks)

        # Min-heap of negative remaining counts -> acts as a max-heap of ready tasks.
        ready_heap = [-count for count in counts.values()]
        heapq.heapify(ready_heap)

        # FIFO queue of tasks currently cooling down: (ready_time, neg_remaining_count).
        cooldown = deque()

        time = 0

        while ready_heap or cooldown:
            time += 1

            if ready_heap:
                remaining_neg = heapq.heappop(ready_heap) + 1  # -3 -> -2
                if remaining_neg < 0:
                    ready_at = time + n
                    cooldown.append((ready_at, remaining_neg))
            else:
                # Nothing is ready, so fast-forward straight to the next cooldown expiration.
                time = cooldown[0][0]

            # Release every task whose cooldown has finished at `time`.
            while cooldown and cooldown[0][0] == time:
                ready_at, remaining_neg = cooldown.popleft()
                heapq.heappush(ready_heap, remaining_neg)

        return time