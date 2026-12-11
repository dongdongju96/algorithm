"""{number}. {slug}

https://leetcode.com/problems/{slug}/
"""


class Solution:
    def solve(self, nums):  # LeetCode의 함수 형태로 바꾸세요
        pass


def run_tests():
    cases = [
        # (입력, 기대값)
    ]
    if not cases:
        print("cases에 테스트를 추가하세요.")

    for data, expected in cases:
        got = Solution().solve(data)
        result = "PASS" if got == expected else "FAIL"
        print(f"{result}  input={data}  got={got}  expected={expected}")


if __name__ == "__main__":
    run_tests()
