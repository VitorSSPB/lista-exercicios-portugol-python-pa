def somar(a, b):
	return a + b
 
def subtrair(a, b):
	return a - b
 
def multiplicar(a, b):
	return a * b
 
def dividir(a, b):
	if b != 0:
    	return a / b
	else:
    	print("Erro: divisão por zero")
    	return None
 
print("1 - Somar")
print("2 - Subtrair")
print("3 - Multiplicar")
print("4 - Dividir")
print("0 - Sair")
opcao = int(input("Escolha uma opção: "))
if opcao != 0:
	a = float(input("Digite o primeiro número: "))
	b = float(input("Digite o segundo número: "))
	if opcao == 1:
        print(f"Resultado: {somar(a, b):.2f}")
	elif opcao == 2:
        print(f"Resultado: {subtrair(a, b):.2f}")
	elif opcao == 3:
        print(f"Resultado: {multiplicar(a, b):.2f}")
	elif opcao == 4:
    	resultado = dividir(a, b)
    	if resultado is not None:
            print(f"Resultado: {resultado:.2f}")
