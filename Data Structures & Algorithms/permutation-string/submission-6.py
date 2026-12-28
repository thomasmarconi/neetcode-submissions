class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_chars = self.countChars(s1)
        l = 0
        substr_chars = self.countChars(s2[l:l+len(s1)])
        while l + len(s1) <= len(s2):
            print(s2[l:l+len(s1)])
            if substr_chars == s1_chars:
                return True
            else:
                substr_chars[self.getIndex(s2[l])] -= 1
                r = l + len(s1)
                if r >= len(s2):
                    break
                substr_chars[self.getIndex(s2[r])] += 1
                l += 1

        return False

    def countChars(self, string):
        char_counts = [0] * 26
        for ch in string:
            char_counts[ord(ch) - ord('a')] += 1
        return char_counts

    def getIndex(self, char):
        return ord(char) - ord('a')