class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        i = len(arr) - 1
        maxRight = -1
        while i >= 0:
            curr = arr[i]
            arr[i] = maxRight
            maxRight = max(maxRight, curr)
            i -= 1
        
        return arr
        