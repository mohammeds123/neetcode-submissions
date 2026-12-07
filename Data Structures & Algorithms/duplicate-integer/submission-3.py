class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashMap = {} # value : count

        for i in nums:
            if i in hashMap:
                return True
            else:
                hashMap[i] = 1
        return False