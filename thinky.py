import os

gamestate = "running"
grid = [["A", "B", "C"], ["#", "#", "#"], ["a", "b", "c"]]
piecea = [2, 0, False]
pieceb = [2, 1, False]
piecec = [2, 2, False]
pieceA = [0, 0, False]
pieceB = [0, 1, False]
pieceC = [0, 2, False]
file = open("memory.txt", "r")
select = ""
memory = []
for i in file:
    memory.append(i)
file.close()
out = open("memory.txt", "w")

def findmoves(corrd: list, sq: list):
    moves = []
    if corrd[0] != 0 and corrd[1] != 0:
        if sq[corrd[0]-1][corrd[1]-1] != "#" and sq[corrd[0]-1][corrd[1]-1] != "a" and sq[corrd[0]-1][corrd[1]-1] != "b" and sq[corrd[0]-1][corrd[1]-1] != "c":
            moves.append([corrd[0]-1, corrd[1]-1])
    if corrd[0] != 0 and corrd[1] != 2:
            if sq[corrd[0]-1][corrd[1]+1] != "#" and sq[corrd[0]-1][corrd[1]+1] != "a" and sq[corrd[0]-1][corrd[1]+1] != "b" and sq[corrd[0]-1][corrd[1]+1] != "c":
                moves.append([corrd[0]-1, corrd[1]+1])
    if corrd[0] != 0:
        if sq[corrd[0]-1][corrd[1]] == "#":
            moves.append([corrd[0]-1, corrd[1]])
    return moves

def checkdeath(piece: list):
    if piece[0] == pieceA[0] and piece[1] == pieceA[1]:
        pieceA[2] = True
    if piece[0] == pieceB[0] and piece[1] == pieceB[1]:
        pieceB[2] = True
    if piece[0] == pieceC[0] and piece[1] == pieceC[1]:
        pieceC[2] = True

while gamestate == "running":
    print(grid[0][0] + grid[0][1] + grid[0][2])
    print(grid[1][0] + grid[1][1] + grid[1][2])
    print(grid[2][0] + grid[2][1] + grid[2][2], "\n")
    select = input("input? (move, surrender) \n")
    if select == "move":
        piece = input("\npiece? (a, b, c) \n")
        moves = [[0, 0]]
        if piece[0] == "a":
            moves = findmoves(piecea, grid)
        if piece[0] == "b":
            moves = findmoves(pieceb, grid)
        if piece[0] == "c":
            moves = findmoves(piecec, grid)
        print("")
        print(moves)
        select = input("omove? (0 - " + str(len(moves)-1) + ") \n")
        if piece[0] == "a":
            piecea[0] = moves[int(select[0])][0]
            piecea[1] = moves[int(select[0])][1]
            checkdeath(piecea)
        if piece[0] == "b":
            pieceb[0] = moves[int(select[0])][0]
            pieceb[1] = moves[int(select[0])][1]
            checkdeath(pieceb)
        if piece[0] == "c":
            piecec[0] = moves[int(select[0])][0]
            piecec[1] = moves[int(select[0])][1]
            checkdeath(piecec)

        grid[0][0] = "#"
        grid[0][1] = "#"
        grid[0][2] = "#"
        grid[1][0] = "#"
        grid[1][1] = "#"
        grid[1][2] = "#"
        grid[2][0] = "#"
        grid[2][1] = "#"
        grid[2][2] = "#"

        if not piecea[2]:
            grid[piecea[0]][piecea[1]] = "a"
        if not pieceb[2]:
            grid[pieceb[0]][pieceb[1]] = "b"
        if not piecec[2]:
            grid[piecec[0]][piecec[1]] = "c"
        if not pieceA[2]:
            grid[pieceA[0]][pieceA[1]] = "A"
        if not pieceB[2]:
            grid[pieceB[0]][pieceB[1]] = "B"
        if not pieceC[2]:
            grid[pieceC[0]][pieceC[1]] = "C"
        print("")
        
        


    if select == "surrender":
        gamestate = "win"

    if select == "debug-break":
        gamestate = "break"

for i in memory:
    out.write(i)