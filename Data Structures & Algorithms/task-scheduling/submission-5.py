import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        readyQueue = []

        coolingQueue = deque()

        counter = Counter(tasks)    
        for task, count in counter.items():
            # max heap, want most common words at top
            heapq.heappush(readyQueue, -count)
        
        time = 0
        while readyQueue or coolingQueue:
            time += 1
            # process readyQ first
            if readyQueue:
                count = -heapq.heappop(readyQueue) - 1
                if count > 0:
                    coolingQueue.append((time + n, count))
            else:
                time = coolingQueue[0][0] 

            while coolingQueue and coolingQueue[0][0] == time:
                _, count = coolingQueue.popleft()
                heapq.heappush(readyQueue, -count)

        return time
             