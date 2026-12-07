class Solution(object):
    def longestConsecutive(self, nums):
        hashset = set(nums)
        longest = 0

        for num in hashset:
            if num - 1 not in hashset:
                count = 1
                current = num

                while current + 1 in hashset:
                    current += 1
                    count += 1

                longest = max(longest, count)

        return longest

s = Solution()
nums = [100, 4, 200, 1, 3, 2]
print(s.longestConsecutive(nums))   

"""
output: 4
The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
"""