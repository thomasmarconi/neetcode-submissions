class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        ans = ""
        candidate = ""
        while True:
            for i, s in enumerate(strs):
                if s[:len(ans)] != ans:
                    return candidate
                if i == len(strs) - 1:
                    candidate = ans
                    if len(ans) == len(s):
                        return candidate
                    ans += s[len(ans)]