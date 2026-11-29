class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool

        def getRow(val):
            return board[val]


        def getColumn(val):
            return [row[val] for row in board]


        def getSubBox(val):
            row = [row[(val%3)*3:(1+val%3)*3] for row in board[(val//3)*3:(1+val//3)*3]]
            return row[0] + row[1] + row[2]


        def checkDuplicate(val):
            # val = ['8', '6', '.', '8', '4', '7', '.', '.', '.']
            # removes "." from list
            val = [x for x in val if x != "."]
            # return true if there is a duplicate
            return len(val) != len(set(val))

        for i in range(9):
            if checkDuplicate(getRow(i)) or checkDuplicate(getColumn(i)) or checkDuplicate(getSubBox(i)):
                return False
        return True
        """
        setRow    = [set(),set(),set(),set(),set(),set(),set(),set(),set()]
        setColumn = [set(),set(),set(),set(),set(),set(),set(),set(),set()]
        setSubBox = [set(),set(),set(),set(),set(),set(),set(),set(),set()]
        for r in range(9):
            for c in range(9):
                x = board[r][c]
                b = r // 3 * 3  + c // 3
                if x != ".":
                    if x in setRow[r] or x in setColumn[c] or x in setSubBox[b]:
                        return False
                    else:
                        setRow[r].add(x)
                        setColumn[c].add(x)
                        setSubBox[b].add(x)
        return True
