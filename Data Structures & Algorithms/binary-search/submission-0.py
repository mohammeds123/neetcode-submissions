class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        while l <= r:
            h = (l + r) // 2
            if nums[h] > target:
                r = h - 1
            elif nums[h] < target:
                l = h + 1     
            else:
                return h
        return -1