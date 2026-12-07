# Solve it in two stpes: first, find the corrsponding row, and then look for the column.
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        m, n = len(matrix), len(matrix[0])

        u = 0
        d = len(matrix) - 1

        while d >= u:
            mid = (u + d) // 2
            # print(mid)
            if target >  matrix[mid][-1]:
                u = mid + 1
            elif target <  matrix[mid][0]:
                d = mid - 1
            elif target >= matrix[mid][0] and target <= matrix[mid][-1]:       
                break

        row = mid
        l = 0
        r = n - 1

        while r >= l:
            mid = (r + l) // 2
            if target > matrix[row][mid]:
                l = mid + 1

            elif target < matrix[row][mid]:
                r = mid - 1

            elif target == matrix[row][mid]:
                return True

        return False

        

            

        


            