x1, y1 = 0, 0
x2, y2 = 3, 0

startaxis = (x1, y1)
exitaxis = (x2, y2)

print("Your goal is to reach the exit at:", exitaxis)

while startaxis != exitaxis:
    move = input("Enter direction (left/right/up/down): ").lower()
    
    if move == "left":
        x1 -= 1
    elif move == "right":
        x1 += 1
    elif move == "up":
        y1 += 1
    elif move == "down":
        y1 -= 1
    else:
        print("Invalid direction! Try again.")
        continue  
    
    startaxis = (x1, y1) 
    print("You are at:", startaxis)
    print("Exit is at:", exitaxis)

print("You have reached the exit!")
