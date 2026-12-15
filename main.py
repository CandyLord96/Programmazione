# for n in range(1, 15):
#     # controlla se n è dispari
#     if n % 2 != 0:
#         print(n)
#         for p in range(3):
#             print("Stocazzo", n)
#     if n > 8:
#         print("Bastadi chiamo da Reggioemilia", n)
#     if n % 2 == 0 and n <= 8:
#         print("A Paolo")
# Compito a casa: Stampa le tabelline dall'1 al 10

# scrive in ordine le tabelline dall'uno al dieci
for n in range(1, 11):
    for k in range(1, 11):
        print(n, " x ", k, " = ", n * k)
