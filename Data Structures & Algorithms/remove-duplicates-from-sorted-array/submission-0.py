class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        L, R = 0, 1
        k = 1

        while R < len(nums):
            Lval = nums[L]
            Rval = nums[R]

            if Lval == Rval:
                R += 1
            else: 
                L += 1
                nums[L] = Rval
                k += 1
        return k
