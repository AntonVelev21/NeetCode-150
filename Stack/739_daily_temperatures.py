class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        descending_temperatures_by_indexes_stack = []
        result = []

        for i, temp in enumerate(temperatures):
            result.append(0)
            while descending_temperatures_by_indexes_stack:
                last_temp_index = descending_temperatures_by_indexes_stack[-1]
                last_temp = temperatures[last_temp_index]
                if last_temp < temp:
                    days = i - last_temp_index
                    result[last_temp_index] += days
                    descending_temperatures_by_indexes_stack.pop()
                else:
                    break
            descending_temperatures_by_indexes_stack.append(i)

        return result


with open('data.txt', 'r') as file:
    data = [int(x) for x in file.read().split(',')]
    print(Solution().dailyTemperatures(temperatures=data))


