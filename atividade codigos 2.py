#1 Número primo
python
num = int(input("Digite um número: "))
primo = True
if num <= 1:
    primo = False
else:
    for i in range(2, num):
        if num % i == 0:
            primo = False
            break
print("É primo" if primo else "Não é primo")
#2Divisores de não primos
python
num = int(input("Digite um número: "))
divisores = []
for i in range(2, num):
    if num % i == 0:
        divisores.append(i)
if len(divisores) == 0:
    print("É primo")
else:
    print("Não é primo. Divisores:", divisores)
#3Primos até N e número de divisões
python
N = int(input("Digite um número: "))
divisoes = 0
for num in range(2, N+1):
    primo = True
    for i in range(2, num):
        divisoes += 1
        if num % i == 0:
            primo = False
            break
    if primo:
        print(num)
print("Total de divisões:", divisoes #4 Média de N notas
python
N = int(input("Quantas notas? "))
soma = 0
for i in range(N):
    nota = float(input("Nota: "))
    soma += nota
print("Média:", soma / N)
#5 Média de idades da turma
python
n = int(input("Quantas pessoas? "))
soma = 0
for i in range(n):
    idade = int(input("Idade: "))
    soma += idade
media = soma / n
if media <= 25:
    print("Turma jovem")
elif media <= 60:
    print("Turma adulta")
else:
    print("Turma idosa")
#6 Votação
python
eleitores = int(input("Número de eleitores: "))
votos = [0, 0, 0]
for i in range(eleitores):
    voto = int(input("Vote (1, 2 ou 3): "))
    if voto in [1, 2, 3]:
        votos[voto-1] += 1
print("Candidato 1:", votos[0])
print("Candidato 2:", votos[1])
print("Candidato 3:", votos[2])
#7 Média de alunos por turma
python
turmas = int(input("Quantas turmas? "))
total = 0
for i in range(turmas):
    alunos = int(input("Alunos da turma: "))
    if alunos > 40:
        alunos = 40
    total += alunos
print("Média:", total / turmas)
#8 Coleção de CDs
python
qtd = int(input("Quantos CDs? "))
total = 0
for i in range(qtd):
    valor = float(input("Valor do CD: "))
    total += valor
print("Total:", total)
print("Média:", total / qtd)
#9 Tabela de preços (R$1,99)
python
print("Lojas Quase Dois - Tabela de preços")
for i in range(1, 51):
    print(f"{i} - R$ {i*1.99:.2f}")
#10  Tabela de preços de pães
python
preco = float(input("Preço do pão: "))
print("Panificadora Pão de Ontem - Tabela de preços")
for i in range(1, 51):
    print(f"{i} - R$ {i*preco:.2f}")
#11 Caixa registradora
python
while True:
    total = 0
    produto = 1
    while True:
        preco = float(input(f"Produto {produto}: R$ "))
        if preco == 0:
            break
        total += preco
        produto += 1
    print("Total:", total)
    dinheiro = float(input("Dinheiro: R$ "))
    print("Troco:", dinheiro - total)
#12  Fatorial
python
num = int(input("Digite um número: "))
fatorial = 1
for i in range(num, 0, -1):
    fatorial *= i
print(f"{num}! = {fatorial}")
#13 Temperaturas
python
temps = []
while True:
    t = input("Digite temperatura (ou 'fim'): ")
    if t == "fim":
        break
    temps.append(float(t))
print("Menor:", min(temps))
print("Maior:", max(temps))
print("Média:", sum(temps)/len(temps))
#15 Lista de primos até N
python
N = int(input("Digite um número: "))
for num in range(2, N+1):
    primo = True
    for i in range(2, num):
        if num % i == 0:
            primo = False
            break
    if primo:
        print(num)
#16 Tabuada personalizada
python
num = int(input("Montar a tabuada de: "))
inicio = int(input("Começar por: "))
fim = int(input("Terminar em: "))
if fim < inicio:
    print("Erro: fim menor que início")
else:
    for i in range(inicio, fim+1):
        print(f"{num} x {i} = {num*i}")
#18 Academia
python
alturas = []
pesos = []
codigos = []
while True:
    codigo = int(input("Código (0 para sair): "))
    if codigo == 0:
        break
    altura = float(input("Altura: "))
    peso = float(input("Peso: "))
    codigos.append(codigo)
    alturas.append(altura)
    pesos.append(peso)
print("Mais alto:", codigos[alturas.index(max(alturas))], max(alturas))
print("Mais baixo:", codigos[alturas.index(min(alturas))], min(alturas))
print("Mais gordo:", codigos[pesos.index(max(pesos))], max(pesos))
print("Mais magro:", codigos[pesos.index(min(pesos))], min(pesos))
print("Média altura:", sum(alturas)/len(alturas))
print("Média peso:", sum(pesos)/len(pesos))
#19  Salário com aumentos
python
salario = 1000
ano = 1996
percentual = 1.5/100
while ano <= 2026:
    salario += salario * percentual
    percentual *= 2
    ano += 1
print("Salário atual:", salario)
#20 Estatística de cidades
python
cidades = []
veiculos = []
acidentes = []
for i in range(5):
    codigo = int(input("Código da cidade: "))
    v = int(input("Número de veículos: "))
    a = int(input("Número de acidentes: "))
    cidades.append(codigo)
    veiculos.append(v)
    acidentes.append(a)
indice = [a/v for a,v in zip(acidentes, veiculos)]
print("Maior índice:", max(indice), "Cidade:", cidades[indice.index(max(indice))])
print("Menor índice:", min(indice), "Cidade:", cidades[indice.index(min(indice))])
print("Média veículos:", sum(veiculos)/5)
print("Média acidentes (<2000 veículos):", sum(a for a,v in zip(acidentes,veiculos) if v<2000)/len([v for v in veiculos if v<2000]))