class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        need = self.countChars(s1)
        window = self.countChars(s2[:m])
        if window == need:
            return True
        for r in range(m, len(s2)): 
            window[self.getIndex(s2[r])] += 1
            window[self.getIndex(s2[r - m])] -= 1
            if window == need:
                return True
        return False

    def countChars(self, string):
        char_counts = [0] * 26
        for ch in string:
            char_counts[ord(ch) - ord('a')] += 1
        return char_counts

    def getIndex(self, char):
        return ord(char) - ord('a')