class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        left = 0
        right = sum(nums)
        n = len(nums)
        mini = float('inf')
        ind = n + 1

        for i in range(n):
            left += nums[i]
            right -= nums[i]

            leftAvg = left // (i + 1)
            rightAvg = 0 if i == n-1 else right // (n-i-1)

            diff = abs(leftAvg - rightAvg)
            if diff < mini:
                mini = diff
                ind = i
        return ind