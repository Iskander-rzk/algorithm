


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        strs.sort()
        prefix = ""
        n = len(strs)
        for i in range(len(strs[0])):
            for j in range(1, n):
                if i >= len(strs[j]) or strs[0][i] != strs[j][i]:
                    return prefix
            prefix += strs[0][i]
        return prefix

    def isValid(self, s: str) -> bool:
        l = []
        for i in range(len(s)):
            if s[i] in "({[":
                l.append(s[i])
            elif len(l) == 0:
                return False
            elif s[i] == ")" and l[-1] != "(":
                return False
            elif s[i] == "]" and l[-1] != "[":
                return False
            elif s[i] == "}" and l[-1] != "{":
                return False
            else:
                l.pop()
        if len(l) != 0:
            return False
        return True

    def lengthOfLongestSubstring(self, s: str) -> int:
        max_n = 0
        l = 0
        a = []
        for i in range(len(s)):
            while s[i] in a:
                a.pop(0)
            a.append(s[i])
            max_n = max(len(a), max_n)

        return max_n






s = Solution()
print(s.lengthOfLongestSubstring("tmmzuxt"))
