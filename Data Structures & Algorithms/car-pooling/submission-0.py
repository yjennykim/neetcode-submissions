class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        ride = []

        for num, fr, to in trips:
            heapq.heappush(ride, (fr, num))
            heapq.heappush(ride, (to, -num)) 
        
        if not ride: return True
        passengers = 0
        while ride:
            dist = ride[0][0]
            while ride and ride[0][0] == dist:
                _, num = heapq.heappop(ride)
                passengers += num
            
            if passengers > capacity: return False
        
        return True 