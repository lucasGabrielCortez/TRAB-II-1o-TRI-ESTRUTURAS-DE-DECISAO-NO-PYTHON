#Exercício 1
n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
if n1 > n2:
  print(f"O maior número é {n1}")
else:
  print(f"O maior número é {n2}")
#Exercício 2
valor = float(input("Digite um valor: "))
if valor >= 0:
  print("O valor é positivo.")
else:
  print("O valor é negativo.")
#Exercício 3
sexo = input("Digite o sexo (F para Feminino ou M para Masculino): ").upper()
if sexo == 'F':
  print("Feminino")
elif sexo == 'M':
  print("Masculino")
else:
  print("Sexo Inválido")

#Exercício 4
letra = input("Digite uma letra: ").lower()
if letra in 'aeiou':
  print("Vogal")
else:
  print("Consoante")
#Exercício 5
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2) / 2
if media == 10:
  print("Aprovado com Distinção")
elif media >= 7:
  print("Aprovado")
else:
  print("Reprovado")

#Exercício 6
preco1 = float(input("Digite o preço do primeiro produto: "))
preco2 = float(input("Digite o preço do segundo produto: "))
preco3 = float(input("Digite o preço do terceiro produto: "))
mais_barato = min(preco1, preco2, preco3)
print(f"O produto mais barato custa R$ {mais_barato:.2f}")

#Exercício 7
turno = input(
    "Em que turno você estuda? Digite M para matutino, V para vespertino ou N para noturno: "
).upper()
if turno == 'M':
  print("Bom Dia!")
elif turno == 'V':
  print("Boa Tarde!")
elif turno == 'N':
  print("Boa Noite!")
else:
  print("Valor Inválido!")

#Exercício 8
salario = float(input("Digite o seu salário: "))
if salario <= 280:
  aumento = 0.20
elif salario <= 700:
  aumento = 0.15
elif salario <= 1500:
  aumento = 0.10
else:
  aumento = 0.05
valor_aumento = salario * aumento
novo_salario = salario + valor_aumento
print(f"Salário antes do reajuste: R$ {salario:.2f}")
print(f"Percentual de aumento: {aumento*100}%")
print(f"Valor do aumento: R$ {valor_aumento:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")

#Exercício 9
dia = int(input("Digite um número de 1 a 7: "))
dias = {
    1: "Domingo",
    2: "Segunda",
    3: "Terça",
    4: "Quarta",
    5: "Quinta",
    6: "Sexta",
    7: "Sábado"
}

if dia in dias:
  print(f"O dia correspondente é {dias[dia]}")
else:
  print("Valor inválido!")

#Exercício 10
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2) / 2
if media >= 9.0:
  conceito = 'A'
  status = "APROVADO"
elif media >= 7.5:
  conceito = 'B'
  status = "APROVADO"
elif media >= 6.0:
  conceito = 'C'
  status = "APROVADO"
elif media >= 4.0:
  conceito = 'D'
  status = "REPROVADO"
else:
  conceito = 'E'
  status = "REPROVADO"
print(f"Notas: {nota1}, {nota2}")
print(f"Média: {media}")
print(f"Conceito: {conceito}")
print(f"Status: {status}")

#Exercício 11
import math
a = float(input("Digite o valor de a: "))
if a == 0:
  print("A equação não é do segundo grau.")
else:
  b = float(input("Digite o valor de b: "))
  c = float(input("Digite o valor de c: "))
  delta = b**2 - 4 * a * c
  if delta < 0:
    print("A equação não possui raízes reais.")
  elif delta == 0:
    raiz = -b / (2 * a)
    print(f"A equação possui uma raiz real: {raiz}")
  else:
    raiz1 = (-b + math.sqrt(delta)) / (2 * a)
    raiz2 = (-b - math.sqrt(delta)) / (2 * a)
    print(f"A equação possui duas raízes reais: {raiz1} e {raiz2}")

#Exercício 12
perguntas = [
    "Telefonou para a vítima? (S/N)", "Esteve no local do crime? (S/N)",
    "Mora perto da vítima? (S/N)", "Devia para a vítima? (S/N)",
    "Já trabalhou com a vítima? (S/N)"
]

respostas = 0

for pergunta in perguntas:
  resposta = input(pergunta).upper()
  if resposta == 'S':
    respostas += 1

if respostas == 2:
  print("Você é suspeito.")
elif 3 <= respostas <= 4:
  print("Você é cúmplice.")
elif respostas == 5:
  print("Você é o assassino!")
else:
  print("Você é inocente.")


