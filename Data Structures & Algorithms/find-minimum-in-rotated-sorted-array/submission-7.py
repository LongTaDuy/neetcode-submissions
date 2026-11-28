class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = float('inf')
        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break
            mid = (l + r) // 2
            # second half
            if nums[mid] < nums[l]:
                res = min(res, nums[mid])
                r = mid - 1
            # first half
            else:
                res = min(res, nums[mid])
                l = mid + 1
        return res

                
