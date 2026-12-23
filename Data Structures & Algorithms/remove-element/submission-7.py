class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        if len(nums) == 0:
            return 0

        if len(nums) == 1:
            if nums[0] == val:
                return 0
            else:
                return 1
        
        allVal = True
        for num in nums:
            if num != val:
                allVal = False
                break
        if allVal:
            return 0
        
        noVal = True
        for num in nums:
            if num == val:
                noVal = False
                break
        if noVal:
            return len(nums)

        right = len(nums) - 1
        left = 0;

        while right > left and nums[right] == val:
            right -= 1

        while left < right:
            print('first', nums, left, right)
            if nums[left] == val:
                temp = nums[right]
                nums[right] = nums[left]
                nums[left] = temp

                while right > left and nums[right] == val:
                    right -= 1
            left += 1

        return left + 1 if nums[left] != val else left
        