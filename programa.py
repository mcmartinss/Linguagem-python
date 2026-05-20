m: int; n: int

m=int(input("Quantas linhas tera a matriz? "))
n=int(input("Quantas colunas tera a matriz? "))

mat: [[int]] = [[0 for x in range(n)] for y in range(m)]

for i in range(0, m):
    for j in range(0, n):
        mat[i][j] = int(input(f"Elemento[{i},{j}]: "))

print()
print("MATRIZ DIGITADA:")
for i in range(0, m):
    for j in range(0, n):
        print(f"{mat[i][j]} ", end="")
    print()