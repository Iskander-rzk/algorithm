class ListNode:

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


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


    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        c = nums1 + nums2
        c.sort()
        n = len(c) // 2
        if len(c) % 2 == 0:
            return (c[n] + c[n-1]) / 2
        else:
            return c[n]

    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        num = ListNode(0)
        curr = num
        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                newNode = ListNode(list1.val)
                list1 = list1.next
            else:
                newNode = ListNode(list2.val)
                list2 = list2.next
            curr.next = newNode
            curr = curr.next
        curr.next = list1 or list2
        return num.next

    def removeDuplicates(self, nums: list[int]) -> int:
        n = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                nums[n] = nums[i]
                n += 1

        return n

    def removeElement(self, nums: list[int], val: int) -> int:
        n = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[n] = nums[i]
                n += 1

        return n

    def strStr(self, haystack: str, needle: str) -> int:
        for i in range(len(haystack)):
            if i+len(needle) <= len(haystack) and haystack[i:i+len(needle)] == needle:
                return i

        return -1

    def longestPalindrome(self, s: str) -> str:
        palindrome = s[:1]
        for i in range(len(s)):
            for left, right in [(i, i), (i, i + 1)]:
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    if right - left + 1 > len(palindrome):
                        palindrome = s[left:right + 1]

                    left -= 1
                    right += 1

        return palindrome




s = Solution()
print(s.longestPalindrome("babad"))
