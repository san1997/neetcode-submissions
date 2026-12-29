class Solution:

    def checkRow(self, board, row):
        ls = list()
        for i in range(9):
            if board[row][i] == '.': continue
            if board[row][i] in ls:
                return False
            ls.append(board[row][i])
        
        return True

    def checkCol(self, board, col):
        ls = list()
        for i in range(9):
            if board[i][col] == '.': continue
            if board[i][col] in ls:
                return False
            ls.append(board[i][col])
        
        return True

    def checkBox(self, board, box):
        x = (box // 3) * 3
        y = (box % 3) * 3
        ls = list()
        for i in range(x, x+3):
            for j in range(y, y+3):
                if board[i][j] == '.':
                    continue
                if board[i][j] in ls:
                    return False
                ls.append(board[i][j])

        return True


    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            if not self.checkRow(board, i):
                print('row', i)
                return False

        for i in range(9):
            if not self.checkCol(board, i):
                print('col', i)
                return False

        for i in range(9):
            if not self.checkBox(board, i):
                print('box', i)
                return False
        
        return True