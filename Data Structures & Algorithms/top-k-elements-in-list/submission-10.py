class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int) # {num, count}
        for num in nums:
            counter[num] += 1
        
        counts = [[] for _ in range(len(nums))]
        for key, count in counter.items():
            counts[count-1].append(key)
        
        res = []
        for i in range(len(nums)-1, -1, -1):
            for num in counts[i]:
                res.append(num)
                if len(res) == k:
                    return res
                
        return res
        # sorted_by_count = sorted([(v,k) for k,v in counter.items()], reverse=True)
        # return [key for count,key in sorted_by_count[:k]]

