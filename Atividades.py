#1
divida = float(input("Digite o valor da dívida: "))
parcelas = [1, 3, 6, 9, 12]
juros = [0, 10, 15, 20, 25]
for i in range(len(parcelas)):
    valor_juros = divida * juros[i] / 100
    valor_total = divida + valor_juros
    valor_parcela = valor_total / parcelas[i]
    print("Dívida:", valor_total, "Juros:", valor_juros, "Parcelas:", parcelas[i], "Parcela:", valor_parcela)


#2
cont1 = cont2 = cont3 = cont4 = 0
while True:
    num = int(input("Digite um número (negativo para parar): "))
    if num < 0:
        break
    if 0 <= num <= 25:
        cont1 += 1
    elif 26 <= num <= 50:
        cont2 += 1
    elif 51 <= num <= 75:
        cont3 += 1
    elif 76 <= num <= 100:
        cont4 += 1
print("0-25:", cont1, "26-50:", cont2, "51-75:", cont3, "76-100:", cont4)

#3
cardapio = {100:1.20, 101:1.30, 102:1.50, 103:1.20, 104:1.30, 105:1.00}
total = 0
while True:
    codigo = int(input("Código do item (0 encerra): "))
    if codigo == 0:
        break
    qtd = int(input("Quantidade: "))
    valor = cardapio[codigo] * qtd
    total += valor
    print("Item:", codigo, "Valor:", valor)
print("Total:", total)

#4
votos = [0,0,0,0]
nulos = brancos = 0
while True:
    voto = int(input("Digite seu voto (0 encerra): "))
    if voto == 0:
        break
    elif 1 <= voto <= 4:
        votos[voto-1] += 1
    elif voto == 5:
        nulos += 1
    elif voto == 6:
        brancos += 1
total = sum(votos) + nulos + brancos
print("Candidatos:", votos)
print("Nulos:", nulos, "Brancos:", brancos)
print("Nulos %:", (nulos/total)*100, "Brancos %:", (brancos/total)*100)

#5
gabarito = ["A","B","C","D","E","E","D","C","B","A"]
notas = []
while True:
    nome = input("Nome do aluno (ENTER sai): ")
    if nome == "":
        break
    acertos = 0
    for i in range(10):
        resp = input(f"Questão {i+1}: ").upper()
        if resp == gabarito[i]:
            acertos += 1
    notas.append(acertos)
    print(nome, "acertos:", acertos)
print("Maior:", max(notas), "Menor:", min(notas), "Alunos:", len(notas), "Média:", sum(notas)/len(notas))


#6
nome = input("Nome do atleta: ")
saltos = []
for i in range(5):
    salto = float(input(f"Salto {i+1}: "))
    saltos.append(salto)
melhor = max(saltos)
pior = min(saltos)
media = (sum(saltos) - melhor - pior) / 3
print("Melhor:", melhor, "Pior:", pior, "Média:", media)


#7
nome = input("Nome do ginasta: ")
notas = []
for i in range(7):
    nota = float(input(f"Nota {i+1}: "))
    notas.append(nota)
melhor = max(notas)
pior = min(notas)
media = (sum(notas) - melhor - pior) / 5
print("Melhor:", melhor, "Pior:", pior, "Média:", media)


#8
num = input("Digite um número: ")
print("Invertido:", num[::-1])

#9
n = int(input("Digite n: "))
soma = 0
m = 1
for i in range(1, n+1):
    soma += i/m
    m += 2
print("Soma:", soma)

#10
N = int(input("Digite N: "))
H = 0
for i in range(1, N+1):
    H += 1/i
print("H:", H)

#11
n = int(input("Digite n: "))
soma = 0
m = 1
for i in range(1, n+1):
    soma += i/m
    m += 2
print("Soma:", soma)

#12
matriz = [[1,2,3],[4,5,6],[7,8,9]]
print("Diagonal principal:", sum(matriz[i][i] for i in range(3)))
print("Diagonal secundária:", sum(matriz[i][2-i] for i in range(3)))

#13
x = 5
cont = sum(linha.count(x) for linha in matriz)
print("Elemento aparece:", cont)

#14
transposta = [[matriz[j][i] for j in range(3)] for i in range(3)]
print("Transposta:", transposta)

#15
maior = max(max(linha) for linha in matriz)
menor = min(min(linha) for linha in matriz)
print("Maior:", maior, "Menor:", menor)


#16
n = 3
m = 3
matriz_padrao = [[i*j for j in range(m)] for i in range(n)]
print("Matriz padrão:", matriz_padrao)


#17
linhas = len(matriz)
colunas = len(matriz[0])
print("É quadrada?", linhas == colunas)

#18
invertida = matriz[::-1]
print("Invertida:", invertida)


#19
texto = input("Digite uma palavra: ")
vogais = "aeiou"
v = c = 0
for letra in texto.lower():
    if letra.isalpha():
        if letra in vogais:
            v += 1
        else:
            c += 1
print("Vogais:", v, "Consoantes:", c)


#20
texto = input("Digite uma palavra: ")
print("Invertida:", texto[::-1])
