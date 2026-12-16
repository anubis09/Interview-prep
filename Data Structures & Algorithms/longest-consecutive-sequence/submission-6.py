class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash_set = set(nums)
        longest = 0
        for n in nums:
            if n-1 not in hash_set:
                seq = 1
                while n + seq in hash_set:
                    seq +=1
                longest = max(longest, seq)
        return longest

        