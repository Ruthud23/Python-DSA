class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        if n > m:
            return False

        prefix = [-1] * n
        suffix = [-1] * n

        j = 0
        for i in range(m):
            if j < n and t[i] == s[j]:
                prefix[j] = i
                j += 1

        j = n - 1
        for i in range(m - 1, -1, -1):
            if j >= 0 and t[i] == s[j]:
                suffix[j] = i
                j -= 1

        for i in range(n):
            left = prefix[i - 1] if i > 0 else -1
            right = suffix[i + 1] if i < n - 1 else m

            if (i == 0 or left != -1) and (i == n - 1 or right != -1):
                if left + 1 < right:
                    return True

        return False