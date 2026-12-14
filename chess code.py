board=[['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
       ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],    #Lowercase letters Black
       ['.', '.', '.', '.', '.', '.', '.', '.'],
       ['.', '.', '.', '.', '.', '.', '.', '.'],  
       ['.', '.', '.', '.', '.', '.', '.', '.'],
       ['.', '.', '.', '.', '.', '.', '.', '.'],
       ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],    #Capital letters White
       ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']]

print("    a b c d e f g h")

for row in range(8):
    print(8-row,'|',end=' ')
    for col in range(8):
        print(board[row][col],end=' ')
        
    print('|',8-row)

print("    a b c d e f g h")