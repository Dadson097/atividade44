# Tabuada Automática
# Peça um número e exiba a tabuada de 1 a 10 usando for.
tabuada = int(input("Informe um número para ver sua tabuada: "))
for i in range(1,11):
    resultado = tabuada*i
    print(f"{tabuada} x {i} = {resultado}")