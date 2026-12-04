import random
def generate_pos(difficulty):
    positions=[]
    for i in range(difficulty):
        c=random.randint(1,difficulty)
        while c in positions:
            c=random.randint(1,difficulty)
        positions.append(c)
    return positions

running=True

difficulty=int(input("Enter the number of positions (>2): "))
while not(difficulty>2):
    difficulty=int(input("Enter the number of positions (>2): "))
print()

user_list=[]
for i in range(1,difficulty+1):
    user_list.append(i)

moves=0
L=generate_pos(difficulty)

while running:
    print("**********************************")
    print("CURRENT STATE OF YOU:")
    print("     ",user_list)
    Count = 0
    for u,o in zip(user_list,L):
        if u==o:
            Count=Count+1
    print()
    if Count == len(user_list):
        print("******WE HAVE A WINNER******")
        print("CONGRATULATIONS YOU WON")
        break
    print("***",Count," ELEMENTS AT RIGHT PLACE        ***")
    print()
    print("MOVES:  ",moves)
    move=True
    print()
    print("TWO ELEMENTS SWAP AT A TIME")
    while move:
        n1=int(input("Enter the first element:  "))
        while n1 not in L:
            n1=int(input("Enter the first element:  "))
        n2=int(input("Enter the second element:  "))
        while n2 not in L:
            n2=int(input("Enter the second element:  "))
        print()
        moves+=1
        i,j=user_list.index(n1),user_list.index(n2)
        user_list[i],user_list[j]=user_list[j],user_list[i]
        print("CURRENT STATE OF YOU:")
        print("     ",user_list)
        print()
        u=input("Enter y to continue or any key to quit...")
        print()
        if not(u.lower()=="y"):
            break
    print("**********************************")
    print()