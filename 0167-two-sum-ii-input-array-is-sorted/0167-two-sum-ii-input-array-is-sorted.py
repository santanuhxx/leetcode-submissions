class Solution(object):
    def twoSum(self, numbers, target):
        def fun(low, high):
            s = numbers[low] + numbers[high]
            return [low + 1, high + 1] if s == target else fun(low + 1, high) if s < target else fun(low, high - 1)
        return fun(0, len(numbers) - 1)