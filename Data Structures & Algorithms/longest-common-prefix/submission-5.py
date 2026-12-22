class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:        
        # ans = ""
        # candidate = ""
        # while True:
        #     for i, s in enumerate(strs):
        #         if s[:len(ans)] != ans:
        #             return candidate
        #         if i == len(strs) - 1:
        #             if len(ans) == len(s):
        #                 return ans
        #             candidate = ans
        #             ans += s[len(ans)]

        prefix = strs[0]
        for s in strs[1:]:
            while not s.startswith(prefix):
                prefix = prefix[:-1]

        return prefix
