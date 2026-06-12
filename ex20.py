def calcular_media(notas):
	return sum(notas) / len(notas)
 
def contar_aprovados(notas):
	cont = 0
	for nota in notas:
    	if nota >= 6:
        	cont += 1
	return cont
 
def melhor_aluno(nomes, notas):
	melhor_nota = notas[0]
	melhor_nome = nomes[0]
	for i in range(1, len(notas)):
    	if notas[i] > melhor_nota:
        	melhor_nota = notas[i]
        	melhor_nome = nomes[i]
	return melhor_nome
 
nomes = []
notas = []
for i in range(5):
    nomes.append(input(f"Nome do aluno {i+1}: "))
    notas.append(float(input(f"Nota do aluno {i+1}: ")))
 
print(f"Média da turma: {calcular_media(notas):.2f}")
print(f"Aprovados: {contar_aprovados(notas)}")
print(f"Melhor aluno: {melhor_aluno(nomes, notas)}")
 

