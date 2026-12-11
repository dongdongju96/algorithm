# 217. Contains Duplicate

- 링크: https://leetcode.com/problems/contains-duplicate/
- 날짜: 2026-12-11
- 문제 요약: 배열에 같은 값이 두 번 이상 있으면 True, 아니면 False
- 첫 접근: 현재 값을 변수 하나(point)에 담아 비교
- 반례: [1, 2, 3, 4] → True가 나옴 (기대값 False)
- 원인: `e == point`는 비교만 하고 if가 없었음. 자기 자신과 비교했고, 이전 값들을 기억하지 않음
- 수정 1: 본 값을 list에 저장. `in list`는 O(n)이라 전체 O(n^2)
- 수정 2: `len(set(nums))`와 `len(nums)` 비교
- 최종 복잡도: 시간 O(n) (평균), 공간 O(n)
- 다음에 떠올릴 힌트: "전에 본 적 있나? / 중복이 있나?" → set
- 혼자 풀었나: △(힌트)
