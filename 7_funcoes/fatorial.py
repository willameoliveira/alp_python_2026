# calcula o fatorial de num supondo que é maior que zero
def fatorial(num):
    resultado = 1
    for i in range(1, num+1):
        resultado *= i
    
    return resultado

# testar a função
num = 1
while num > 0:
    num = int(input("Número: "))
    if num > 0:
        print(f"Fatorial de {num} é {fatorial(num)}")