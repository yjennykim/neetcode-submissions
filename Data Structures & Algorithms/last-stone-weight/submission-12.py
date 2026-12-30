import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        h = []
        for stone in stones:
            heapq.heappush(h, -stone)
        
        while len(h) > 1:
            s1 = abs(heapq.heappop(h))
            s2 = abs(heapq.heappop(h))
            print("Popped", s1, s2)

            diff = s1 - s2 
            if diff != 0:
                print("Adding", -diff)
                heapq.heappush(h, -diff) 
        
        return 0 if len(h) == 0 else abs(h[0])