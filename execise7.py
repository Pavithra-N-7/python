'''Let's learn about list comprehensions! You are given three integers  and  representing the dimensions of a cuboid along with an integer . Print a list of all possible coordinates given by  on a 3D grid where the sum of  is not equal to . Here, . Please use list comprehensions rather than multiple loops, as a learning exercise

x_dim = 1
y_dim = 1
z_dim = 1
n = 1

coordinates = [[x, y, z] for x in range(x_dim + 1) for y in range(y_dim + 1) for z in range(z_dim + 1) if x + y + z != n]'''


x = int(input())
y = int(input())
z = int(input())
n = int(input())
list=[]
for i in range (0,x+1):
    for j in range(0,y+1):
        for k in range(0,z+1):
            if i+j+k != n:
                list.append([i,j,k])

print(list)                  