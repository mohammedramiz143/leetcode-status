from collections import Counter


class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        counts = Counter(answers)
        total = 0

        for x, freq in counts.items():
            group_size = x + 1
            num_groups = (freq + group_size - 1) // group_size
            total += num_groups * group_size

        return total