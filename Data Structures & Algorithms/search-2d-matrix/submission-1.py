class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        u=0
        d=len(matrix)-1
        while u<=d:
            midRow= u+(d-u)//2
            if matrix[midRow][0]>target:
                d=midRow-1
            elif matrix[midRow][-1]<target:
                u=midRow+1
            else:
                l=0
                r=len(matrix[0])-1
                while l<=r:
                    mid=l+(r-l)//2

                    if matrix[midRow][mid]==target:
                        return True
                    elif matrix[midRow][mid]<target:
                        l=mid+1
                    else:
                        r=mid-1
                break
        return False

        