class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        idx = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                if i != idx:
                    nums[idx] = nums[i]
                    nums[i] = 0
                idx += 1
