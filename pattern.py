#activity 1
print("Star triangle:")
for i in range(1,6):
    for j in range(i):
        print("*", end="") 
    print("")

print("Inverted star triangle:")
for i in range(6,1,-1):
    for j in range(i, 1, -1):
        print("*", end="")
    print("")

#activity 2
print("")
def K(a):
    Notes = [2000, 500, 200, 100, 50, 20, 10, 5, 1]
    x = 0
    for i in range(9):
        EJ = Notes[i]
        x = a//EJ
        print("Notes of", EJ, "is", x)
        a = a%EJ

am = int(input("Enter total amount..."))
K(am)
#activity 3
print("")

def NW(nt):
    n1, n2 = 0,1
    count = 0
    while count < nt:
        print(n1)
        nth = n1 + n2
        n1 = n2
        n2 = nth
        count += 1

nt = int(input("How many term?"))

if nt <=0 :
    print("ERROR --", nt, "IS AN INVALID NUMBER.")
    print("PLEASE ENTER A POSITIVE NUMBER.")
else:
    NW(nt)