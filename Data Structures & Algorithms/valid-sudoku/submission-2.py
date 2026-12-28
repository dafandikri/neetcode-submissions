class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        dictRow = {int(num):set() for num in "012345678"}

        dictCol = {int(num):set() for num in "012345678"}

        dictBox = {(int(i) // 3, int(j) // 3):set() for i in "012345678" for j in "012345678"}

        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == ".":
                    continue

                # Row
                if int(board[i][j]) in dictRow[i]:
                    return False
                else:
                    dictRow[i].add(int(board[i][j]))

                # Col
                if int(board[i][j]) in dictCol[j]:
                    return False
                else:
                    dictCol[j].add(int(board[i][j]))

                # Box
                if int(board[i][j]) in dictBox[(i // 3, j // 3)]:
                    return False
                else:
                    dictBox[(i // 3, j // 3)].add(int(board[i][j]))
        return True