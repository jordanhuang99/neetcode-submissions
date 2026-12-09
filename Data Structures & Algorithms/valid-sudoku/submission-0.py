class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = 9
        rowsSet = [set() for _ in range(n)]
        colsSet = [set() for _ in range(n)]
        subBoxesSet = [[set() for _ in range(3)] for _ in range(3)]

        for r in range(n):
            for c in range(n):
                val = board[r][c]
                if val == ".":
                    continue
                
                subBoxR = r // 3
                subBoxC = c // 3
                if val in rowsSet[r] or val in colsSet[c] or val in subBoxesSet[subBoxR][subBoxC]:
                    return False
                
                rowsSet[r].add(val)
                colsSet[c].add(val)
                subBoxesSet[subBoxR][subBoxC].add(val)

        return True