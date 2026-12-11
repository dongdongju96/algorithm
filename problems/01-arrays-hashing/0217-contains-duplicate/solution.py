"""217. Contains Duplicate

https://leetcode.com/problems/contains-duplicate/
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        for i, e in enumerate(nums):
            point = e
            if i > 0:
                e == point
                return True
        return False


def run_tests():
    cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ([1], False),
    ]
    for nums, expected in cases:
        got = Solution().containsDuplicate(nums)
        result = "PASS" if got == expected else "FAIL"
        print(f"{result}  input={nums}  got={got}  expected={expected}")


if __name__ == "__main__":
    run_tests()
