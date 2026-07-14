print("Treinando um pouco de Python!")

#Variaveis:
nome = "Sofia"
idade = 18

print(f"Meu nome é {nome}, e tenho {idade} anos")

#Recebendo valores do usuario usando input
nome = input("Digite o seu nome: ")
idade = int(input("Digite a sua idade: "))

print(f"O seu nome é {nome}, e você tem {idade} anos")

#Controle de autorização de idade para cinema

idade = int(input("Digite a sua idade: "))
autorizacao = True

if idade >= 18:
    print("Acesso liberado")
elif idade >=16 and autorizacao == True:
    print("Acesso liberado com autorização dos pais")
else:
    print("Você não possui autorização para assistir esse filme")

#Tomada de decisão com if/else
nome = input("Como você se chama? ")
idade = int(input("Para continuar preciso saber a sua idade, quantos anos você tem? "))

print(f"Olá {nome}, você possui {idade} anos!")

if idade >= 18:
    print("Você é maior de idade e já pode ir para festas!")
else:
    print("Puts, você ainda é menor de idade e vai ter que esperar um pouquinho a mais! :/"
          )
    
