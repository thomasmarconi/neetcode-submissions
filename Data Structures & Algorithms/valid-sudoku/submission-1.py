class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ret = True
        for i in range(9):
            ret = self.checkLine(board[i]) # horizontal
            if not ret:
                return ret
            ret = self.checkLine([row[i] for row in board]) # vertical
            if not ret:
                return ret
            if i == 0 or 9 % i == 0 and i != 1:
                j = 0
                while j < 9:
                    ret = self.checkLine([element for row in board[i:i+3] for element in (row[j], row[j+1], row[j+2])]) # box but as a line
                    j += 3
                    if not ret:
                        return ret
        return ret

    def checkLine(self, line) -> bool:
        d = []
        for num in line:
            if num == '.':
                continue
            if num in d:
                return False
            d.append(num)
        return True