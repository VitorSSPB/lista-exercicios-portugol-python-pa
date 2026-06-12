peso = float(input("Digite o peso (kg): "))
altura = float(input("Digite a altura (m): "))
imc = peso / (altura ** 2)
if imc < 18.5:
	print("Abaixo do peso")
elif imc < 25.0:
    print("Normal")
elif imc < 30.0:
    print("Sobrepeso")
else:
    print("Obesidade")