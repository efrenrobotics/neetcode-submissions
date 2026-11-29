class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # [1,2,3,4] 
        #  left  right
        left = 0
        right = len(numbers) - 1


        while left < right:
            if(numbers[left] + numbers[right] == target):
                return [left + 1, right + 1]

            if (numbers[left] + numbers[right]) > target:
                right -= 1
            elif (numbers[left] + numbers[right]) < target:
                left += 1

        return [-1, -1]