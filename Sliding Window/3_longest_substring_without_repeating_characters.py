class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        reviewd_chars = {}
        longest_substring_length = 0
        curr_substring_length = 0
        lastest_start_index = 0

        for i, char in enumerate(s):
            if char not in reviewd_chars:
                curr_substring_length += 1

            else:
                if reviewd_chars[char] < lastest_start_index:
                    curr_substring_length += 1
                    reviewd_chars[char] = i
                    continue

                if curr_substring_length > longest_substring_length:
                    longest_substring_length = curr_substring_length

                curr_substring_length = i - reviewd_chars[char]
                if curr_substring_length == 1:
                    lastest_start_index = i
                else:
                    lastest_start_index = reviewd_chars[char] + 1

            reviewd_chars[char] = i


        if curr_substring_length > longest_substring_length:
            longest_substring_length = curr_substring_length

        return longest_substring_length

