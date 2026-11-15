class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        low , high = 0 ,len(numbers)-1
        while low<high:
            if numbers[low]+numbers[high]==target:
                return [low+1,high+1]
            elif numbers[low]+numbers[high]<target:
                low =low+1
            else:
                high=high-1
        return -1
