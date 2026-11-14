class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:

        def first():
            low, high = 0, len(nums) - 1
            var = -1

            while low <= high:
                mid = (low + high) // 2

                if nums[mid] == target:
                    var = mid
                    high = mid - 1

                elif nums[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

            return var

        def last():
            low, high = 0, len(nums) - 1
            var = -1

            while low <= high:
                mid = (low + high) // 2

                if nums[mid] == target:
                    var = mid
                    low = mid + 1

                elif nums[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

            return var

        return [first(), last()]