class Solution:
    def has_no_duplicates(self, group: List[str]) -> bool:
        for item in group:
            if item != "." and group.count(item) > 1:
                return False
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = board
        columns = [[board[r][c] for r in range(9)] for c in range(9)]
        boxes = []
        for box_row in range(3):
            for box_col in range(3):
                box = []
                for r in range(box_row * 3, box_row * 3 + 3):
                    for c in range(box_col * 3, box_col * 3 + 3):
                        box.append(board[r][c])
                boxes.append(box)

        for group in rows + columns + boxes:
            if not self.has_no_duplicates(group):
                return False
        return True