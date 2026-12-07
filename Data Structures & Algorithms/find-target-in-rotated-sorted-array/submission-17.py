class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r + 1) // 2
            if nums[m] <= nums[r]:
                # sorted
                if nums[m] <= target <= nums[r]:
                    l = m 
                else:
                    r = m - 1
            elif nums[l] <= nums[m]:
                # sorted
                if nums[l] <= target <= nums[m]:
                    r = m 
                else:
                    l = m + 1

        if nums[l] == target: return l

        return -1