class Solution:
    def search(self, nums: list[int], target: int) -> int:
        middle_index = len(nums) // 2
        first_index = 0
        last_index = len(nums) - 1

        while True:
            middle_num = nums[middle_index]

            if first_index > last_index and middle_num != target:
                return -1

            if middle_num == target:
                return middle_index

            elif middle_num < target:
                first_index = middle_index + 1
                middle_index = (first_index + last_index) // 2

            else:
                last_index = middle_index - 1
                middle_index = (first_index + last_index) // 2


print(Solution().search(nums=[-9998,-5000,0,5000,9998], target=-9999))