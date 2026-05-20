n = int(input("Quantos numeros serão digitados? "))

vet = [0 for i in range(n)]

for i in range(0, n):
    vet[i] = float(input("Digite um numero: "))

print()
print("VALORES = ", end="")
for i in range(0, n):
    print(f"{vet[i]:.1f} ", end="")

print()

soma = 0
for i in range(0, n):
    soma += vet[i]

print(f"SOMA = {soma:.2f}")

media = soma / n
print(f"MEDIA = {media:.2f}")