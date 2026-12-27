class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        rowSets = [set() for _ in range(n)] 
        colSets = [set() for _ in range(n)] 
        boxSets = [set() for _ in range(n)] 

        for row in range(n):
            for col in range(n):
                digit = board[row][col]
                if digit == '.':
                    continue
                box = ((row // 3) * 3) + (col // 3)
                if digit in rowSets[row] or digit in colSets[col] or digit in boxSets[box]:
                    return False
                rowSets[row].add(digit)
                colSets[col].add(digit)
                boxSets[box].add(digit)

        return True