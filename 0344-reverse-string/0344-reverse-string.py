class Solution(object):
    def reverseString(self, s):
        def reverse(arr, low, high):
            if low < high:
                arr[low], arr[high] = arr[high], arr[low]
                reverse(arr, low + 1, high - 1)
        
        reverse(s, 0, len(s) - 1)