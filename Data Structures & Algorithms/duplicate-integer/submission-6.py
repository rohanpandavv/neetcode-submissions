class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numbers = set()
        for key in nums:
            if key in numbers:
                return True
            else:
                numbers.add(key)

        return False