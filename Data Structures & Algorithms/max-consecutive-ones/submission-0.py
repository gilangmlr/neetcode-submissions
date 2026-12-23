class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxOnes = 0
        currOnes = 0
        for num in nums:
            if num == 1:
                currOnes += 1
            else:
                maxOnes = max(maxOnes, currOnes)
                currOnes = 0

        return max(maxOnes, currOnes)
        