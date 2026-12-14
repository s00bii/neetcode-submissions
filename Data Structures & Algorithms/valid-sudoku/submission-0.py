class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #imma have it basically go through each value row
        status = True
        step3 = 0
        for i in range(9):
            #hashtable
            hash = []
            for j in range(9):
                if board[i][j] in hash and board[i][j] != ".":
                    status = False
                else:
                    hash.append(board[i][j])
    
            
        
        #imma do the same now for columns
        for i in range(9):
            #hashtable
            hash = []
            for j in range(9):
                if board[j][i] in hash and board[j][i] != ".":
                    status = False
                else:
                    hash.append(board[j][i])
        
        #now imma do the same but for each 3x3
        #0-2 0-2 0-2 3-5 0-2 6-8
        hash0 = []
        hash1 = []
        hash2 = []
       
        for x in range(3):
            hash0 = []
            hash1 = []
            hash2 = []
            for i in range(3):
                for j in range(3):
                    if board[i+x*3][j] in hash0 and board[i+x*3][j] != ".":
                        status = False
                    else:
                        hash0.append(board[i+x*3][j])
                for j in range(3):
                    if board[i+x*3][j+3] in hash1 and board[i+x*3][j+3] != ".":
                        status = False
                    else:
                        hash1.append(board[i+x*3][j+3])
                for j in range(3):
                    if board[i+x*3][j+6] in hash2 and board[i+x*3][j+6] != ".":
                        status = False
                    else:
                        hash2.append(board[i+x*3][j+6])

        return status
        


                
        