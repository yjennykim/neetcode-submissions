class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int) # {num, count}
        for num in nums:
            counter[num] += 1
        
        sorted_by_count = sorted([(v,k) for k,v in counter.items()], reverse=True)
        # print(sorted_by_count)
        return [key for count,key in sorted_by_count[:k]]
