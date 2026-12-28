class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_chars = self.countChars(s1)
        l = 0
        while l + len(s1) <= len(s2):
            substr = s2[l:l+len(s1)]
            print(substr)
            substr_chars = self.countChars(substr)
            if substr_chars == s1_chars:
                return True
            else:
                l += 1
            
                

        return False

    def countChars(self, string):
        char_counts = [0] * 26
        for ch in string:
            char_counts[ord(ch) - ord('a')] += 1
        return char_counts
    
    def getIndex(self, char):
        return ord(char) - ord('a')