class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sen = set(nums)
        longest = 0

        for i in sen:
            if i-1 not in sen:
                cur = i
                length = 1

                while cur+1 in sen:
                    cur +=1
                    length+=1

                if length > longest:
                    longest = length

        return longest