class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_nums = []
        for num in nums:
            if num not in my_nums:
                my_nums.append(num)
                continue
            else:
                return True
        return False