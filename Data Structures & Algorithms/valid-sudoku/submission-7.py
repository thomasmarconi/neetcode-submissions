class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            row = board[i]
            if not self.checkIfValid(row):
                return False 
            col = [board[r][i] for r in range(9)]
            if not self.checkIfValid(col):
                return False
        for i in range(3):
            for j in range(3):
                box = [board[i * 3][0 + j * 3], board[i * 3][1 + j * 3], board[i * 3][2 + j * 3],
                   board[i * 3 + 1][0 + j * 3], board[i * 3 + 1][1 + j * 3], board[i * 3 + 1][2 + j * 3],
                   board[i * 3 + 2][0 + j * 3], board[i * 3 + 2][1 + j * 3], board[i * 3 + 2][2 + j * 3]]
                if not self.checkIfValid(box):
                    return False
        return True

    def checkIfValid(self, row):
        seen = set()
        for num in row:
            if num == '.':
                continue
            if num in seen:
                return False
            seen.add(num)
        return True