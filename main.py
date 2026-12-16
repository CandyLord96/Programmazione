import random

x = random.randint(1, 20)
for k in range(1, 4):
    n = int(input("Che numero è stato scelto casualmente? "))
    if n == x:
        print("Sei un fottuto sensitivo")
        break
    else:
        if k <= 2:
            print("Prova di nuovo!")
        else:
            print("Non ci siamo proprio... il numero era", x)
