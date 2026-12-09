class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest=0
        sen = set(nums)

        for i in sen:
            if i-1 not in sen:
                current = i
                streak = 1

                while current +1 in sen:
                    current+=1
                    streak+=1

                longest = max(longest,streak)
        return longest