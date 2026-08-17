       #Criação e acesso
numeros = [10, 20, 30, 40, 50]

print("Primeiro:", numeros[0])
print("Terceiro:", numeros[2])
print("Último:", numeros[-1])
print("Quantidade de elementos:", len(numeros))

       #Percorrendo uma lista
numeros = [7, 12, 5, 18, 3, 20]

print("Todos os elementos:")
for numero in numeros:
    print(numero)

print("\nValores maiores que 10:")
for numero in numeros:
    if numero > 10:
        print(numero)
        #Soma dos elementos
numeros = [5, 10, 15, 20, 25, 30, 35, 40]

soma = 0

for numero in numeros:
    soma += numero

print("Soma:", soma)
       #Média de uma lista
notas = [7.5, 8.0, 6.0, 9.5, 5.5]

soma = 0

for nota in notas:
    soma += nota

media = soma / len(notas)

print(f"Média: {media:.2f}")

  #Maior e menor valor
numeros = [15, 8, 32, 4, 27, 10]

maior = numeros[0]
menor = numeros[0]

for numero in numeros:
    if numero > maior:
        maior = numero

    if numero < menor:
        menor = numero

print("Maior valor:", maior)
print("Menor valor:", menor)
      #Contagem de pares e ímpares
      numeros = [2, 7, 10, 15, 18, 21, 24, 31, 40, 43]

pares = 0
impares = 0

for numero in numeros:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Quantidade de pares:", pares)
print("Quantidade de ímpares:", impares)

#Busca de um elemento

numeros = []

for i in range(8):
    numero = int(input(f"Digite o {i + 1}º número: "))
    numeros.append(numero)

pesquisa = int(input("Digite um número para pesquisar: "))

encontrado = False

for numero in numeros:
    if numero == pesquisa:
        encontrado = True
        break

if encontrado:
    print("O número está na lista.")
else:
    print("O número não está na lista.")
    #Posição de um elemento
    nomes = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]

nome_pesquisado = input("Digite um nome: ")

posicao = -1

for i in range(len(nomes)):
    if nomes[i].lower() == nome_pesquisado.lower():
        posicao = i
        break

if posicao != -1:
    print("Nome encontrado na posição:", posicao)
else:
    print("Nome não encontrado.")

    #Inserção e remoção
    numeros = []

for i in range(5):
    numero = int(input(f"Digite o {i + 1}º número: "))
    numeros.append(numero)

print("Lista antes da remoção:", numeros)

remover = int(input("Digite o número que deseja remover: "))

encontrado = False

for i in range(len(numeros)):
    if numeros[i] == remover:
        numeros.pop(i)
        encontrado = True
        break

if not encontrado:
    print("Número não encontrado.")

print("Lista depois da remoção:", numeros)

#Ordenação

numeros = [18, 5, 12, 3, 20, 7, 9]

print("Lista original:", numeros)

crescente = sorted(numeros)
print("Ordem crescente:", crescente)

decrescente = sorted(numeros, reverse=True)
print("Ordem decrescente:", decrescente)

# sorted() cria e retorna uma nova lista ordenada,
# enquanto sort() altera a própria lista original.

#Fatiamento
valores = [10, 20, 30, 40, 50, 60, 70, 80]

print("Quatro primeiros:", valores[:4])
print("Três últimos:", valores[-3:])
print("Posições 2 a 5:", valores[2:6])
print("Lista invertida:", valores[::-1])

#Lista Sem Repetição
numeros = [2, 5, 2, 8, 5, 9, 2, 8, 10]

sem_repeticao = []

for numero in numeros:
    if numero not in sem_repeticao:
        sem_repeticao.append(numero)

print("Lista sem repetição:", sem_repeticao)

#valores acima da média
numeros = []

for i in range(10):
    numero = float(input(f"Digite o {i + 1}º número: "))
    numeros.append(numero)

soma = 0

for numero in numeros:
    soma += numero

media = soma / len(numeros)

print(f"\nMédia: {media:.2f}")
print("Valores acima da média:")

for numero in numeros:
    if numero > media:
        print(numero)
        #compreensão de lista
        numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

quadrados = [numero ** 2 for numero in numeros]
pares = [numero for numero in numeros if numero % 2 == 0]
maiores_que_5 = [numero for numero in numeros if numero > 5]

print("Quadrados:", quadrados)
print("Pares:", pares)
print("Maiores que 5:", maiores_que_5)

#lista de paralelas
nomes = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]
notas = [8.5, 5.5, 7.0, 4.0, 9.0]

for i in range(len(nomes)):
    if notas[i] >= 6:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    print(f"Nome: {nomes[i]} | Nota: {notas[i]:.1f} | Situação: {situacao}")

    #lista de listas
    matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

soma_total = 0

for i in range(3):
    soma_linha = 0

    for j in range(3):
        print(matriz[i][j], end=" ")
        soma_total += matriz[i][j]
        soma_linha += matriz[i][j]

    print(f"| Soma da linha: {soma_linha}")

print("Soma de todos os valores:", soma_total)

#segundo maior valor
numeros = [15, 8, 32, 20, 32, 10, 25]

maior = None
segundo_maior = None

for numero in numeros:
    if maior is None or numero > maior:
        segundo_maior = maior
        maior = numero

    elif numero != maior and (segundo_maior is None or numero > segundo_maior):
        segundo_maior = numero

print("Maior valor:", maior)
print("Segundo maior valor distinto:", segundo_maior)

#frequencia de elementos

numeros = [2, 3, 2, 5, 3, 2]

contados = []

for numero in numeros:
    if numero not in contados:
        quantidade = 0

        for valor in numeros:
            if valor == numero:
                quantidade += 1

        print(f"{numero} aparece {quantidade} vez(es).")
        contados.append(numero)
        #problema real - Controle de Estoque
        produtos = ["Teclado", "Mouse", "Monitor", "Notebook", "Headset"]
quantidades = [12, 25, 4, 3, 8]

produto_pesquisado = input("Digite o produto que deseja consultar: ")

posicao = -1

for i in range(len(produtos)):
    if produtos[i].lower() == produto_pesquisado.lower():
        posicao = i
        break

if posicao != -1:
    print(f"Produto: {produtos[posicao]}")
    print(f"Quantidade atual: {quantidades[posicao]}")

    nova_quantidade = int(input("Digite a nova quantidade: "))
    quantidades[posicao] = nova_quantidade

    print("Quantidade alterada com sucesso.")
else:
    print("Produto não encontrado.")

print("\nProdutos com estoque inferior a 5 unidades:")

for i in range(len(produtos)):
    if quantidades[i] < 5:
        print(f"{produtos[i]}: {quantidades[i]} unidades")

maior_quantidade = quantidades[0]
posicao_maior = 0

for i in range(1, len(quantidades)):
    if quantidades[i] > maior_quantidade:
        maior_quantidade = quantidades[i]
        posicao_maior = i

print("\nProduto com maior estoque:")
print(f"{produtos[posicao_maior]}: {maior_quantidade} unidades")

#problema real - Analise de Vendas
vendas = [1250, 980, 1430, 2100, 1750, 890, 1620]

# Calculando o total
total = 0

for venda in vendas:
    total += venda

# Calculando a média
media = total / len(vendas)

# Encontrando maior e menor venda
maior = vendas[0]
menor = vendas[0]

for venda in vendas:
    if venda > maior:
        maior = venda

    if venda < menor:
        menor = venda

# Contando dias acima da média
dias_acima = 0

for venda in vendas:
    if venda > media:
        dias_acima += 1

percentual = (dias_acima / len(vendas)) * 100

print(f"Total vendido: R$ {total:.2f}")
print(f"Média diária: R$ {media:.2f}")
print(f"Maior venda: R$ {maior:.2f}")
print(f"Menor venda: R$ {menor:.2f}")
print(f"Dias acima da média: {dias_acima}")
print(f"Percentual de dias acima da média: {percentual:.2f}%")

#Observação: Nos exercicios (7,8,9,13,19), utilizei () imput, para permitir interação com o usuário, enquanto nos demais os dados são definidos diretamente nos codigos, conforme pedido.
