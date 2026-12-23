class Solution(object):
    def isValidSudoku(self, board):
        for row in board:
            arr=[]
            for num in row:
                if num!=".":
                    arr.append(num)
            if len(arr)!=len(set(arr)):
                return False
        for col in range(len(board)):
            arr1=[]
            for row in range(len(board)):
                num=board[row][col]
                if num!=".":
                    arr1.append(num)
            if len(arr1)!=len(set(arr1)):
                return False
        for r in range(0,9,3):
            for c in range(0,9,3):
                arr2=[]
                for i in range(r,r+3):
                    for j in range(c,c+3):
                        num=board[i][j]
                        if num!=".":
                            arr2.append(num)
                if len(arr2)!=len(set(arr2)):
                    return False
        return True        
        
        