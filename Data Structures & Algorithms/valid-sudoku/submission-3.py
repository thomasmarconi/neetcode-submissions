class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            if not self.checkLine(board[i]): # horizontal
                return False
            if not self.checkLine([row[i] for row in board]): # vertical
                return False
            if i == 0 or 9 % i == 0 and i != 1:
                j = 0
                while j < 9:
                    if not self.checkLine([element for row in board[i:i+3] for element in (row[j], row[j+1], row[j+2])]): # box but as a line
                        return False
                    j += 3
        return True

    def checkLine(self, line) -> bool:
        d = []
        for num in line:
            if num == '.':
                continue
            if num in d:
                return False
            d.append(num)
        return True