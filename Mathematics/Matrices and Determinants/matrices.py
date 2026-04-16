from __future__ import annotations

class Matrix():
    def __init__(self, matrix: list) -> None:
        self.matrix = matrix
        if len(self.matrix) != 1:
            for row_index in range(len(self.matrix)):
                if row_index != len(self.matrix) - 1:
                    assert len(self.matrix[row_index]) == len(self.matrix[row_index + 1]), "Invalid Matrix!"
        self.order = f"{len(self.matrix)}x{len(self.matrix[0])}"
        self.rows = len(self.matrix)
        self.cols = len(self.matrix[0])
        
    def __str__(self, ) -> str: 
        temp_display_var = "\n" 
        for i in self.matrix:
            temp = "["
            for j in range(len(self.matrix[0])):
                temp += str(i[j]) + ' '
            temp_display_var += temp.strip() + ']'
            temp_display_var += "\n" 
            
        return  temp_display_var
    
    @staticmethod
    def identity(n: int) -> Matrix:
        I = Matrix([[0 for _ in range(n)] for i in range(n)])
        for i in range(n):
            I.matrix[i][i] = 1
        
        return I
    
    @staticmethod
    def zero(rows, cols) -> Matrix:
        Z = Matrix([[0 for _ in range(cols)] for i in range(rows)])
        
        return Z
    
    def get_identity(self): # type: ignore
        assert self.rows == self.cols, "get_identity Matrices only exist for square matrices"
                    
        I = Matrix([[0 for _ in range(len(self.matrix))] for i in range(len(self.matrix))])
        for i in range(len(self.matrix)):
            I.matrix[i][i] = 1
            
        
        return I
    
    def display(self, bdisp=True) -> str:
        """bdisp: (Better Display) will add a new line at both the start and end of the matrix making it look better. This feature can be turned off by setting the parameter to False"""
        temp_display_var = "\n" if bdisp else ""

        for row in self.matrix:
            temp = "["
            for value in row:
                temp += str(value) + " "
            temp_display_var += temp.strip() + "]"
            temp_display_var += "\n"

        if bdisp:
            temp_display_var += "\n"

        return temp_display_var.rstrip()
        # return temp_display_var
        
    def __add__(self, other) -> list:
        assert self.order == other.order, "Both matrices must be of the same order to add"
        C = Matrix([[None for j in range(len(self.matrix[0]))] for i in range(len(self.matrix))])
        
        for r in range(0, len(self.matrix)):
            for r_ in range(0, len(self.matrix[0])):
                C.matrix[r][r_] = self.matrix[r][r_] + other.matrix[r][r_]
                
                
        return C # type: ignore
    
    def __sub__(self, other: Matrix):
        assert self.order == other.order, "Both matrices must be of the same order to add"
        C = Matrix(
            [[0 for j in range(len(self.matrix[0]))] for i in range(len(self.matrix))]
            )
        
        for r in range(0, len(self.matrix)):
            for r_ in range(0, len(self.matrix[0])):
                C.matrix[r][r_] = self.matrix[r][r_] - other.matrix[r][r_]
                
        return C # type: ignore
    
    def __mul__(self, other):
        assert self.cols == other.rows, "Invalid order of matrices!"
        
        C = Matrix( #* of order p x q where p = no. of rows of A and q = no. of cols of B
            [
                [0 for q in range(other.cols)] for p in range(self.rows) # type: ignore
            ]
        )
        
        # i: row of A
        # j: column of B
        # k: shared dimension
        
        for i in range(self.rows): # type: ignore
            for j in range(other.cols):
                for k in range(self.cols): # type: ignore
                    C.matrix[i][j] += self.matrix[i][k] * other.matrix[k][j] # type: ignore
                    
        return C
    
    def __eq__(self, other) -> bool:
        return self.matrix == other.matrix
    
    def __getitem__(self, index):
        return self.matrix[index]
    
    def __setitem__(self, key, value):
        if isinstance(key, tuple):
            i, j = key
            self.matrix[i][j] = value
        else:
            self.matrix[key] = value
        
if __name__ == '__main__':
    
    # A = Matrix(
    #     [[1, 2, 3],
    #      [2, 3, 4],
    #      [3, 4, 5]]
    # )
    
    # B = Matrix(
    #     [[1, 2],
    #      [4, 1],
    #      [3, 2]]
    # )
    
    # C = Matrix(
    #     [[2, 3],
    #      [7, 6]]
    # )
    
    # print(f"A = {A}")
    # print(f"B = {B}")
    # print(f"C = {C}")
    
    # print(f"AB = {A*B}")
    # print(f"BC = {B*C}")
    
    # print(f"I2 = {Matrix.identity(2)}")
    # print(f"Z_3_4 = {Matrix.zero(3, 4)}")
    
    # Z_1_2 = Matrix.zero(1, 2)
    # Z_2_1 = Matrix.zero(2, 1)
    
    # print(f"Z_1_2 = {Z_1_2}")
    # print(f"Z_2_1 = {Z_2_1}")
    
    # print(f"Is Z_1_2 = Z_2_1?\n-> {Z_1_2 == Z_2_1}")
    
    # print(Matrix.display.__doc__)
    A = Matrix(
        [[1, 2, 3],
         [4, 5],
         [1, 2, 3]]
    )
    print(A + A.identity)