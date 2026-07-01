#colocar valor em uma variavel
nome = "Sofia"
#codigo de saida, para mostrar informações na tela
print("Ola,", nome, "! Meu VS Code esta funcionando!")

#o int() transforma o que você digita em numero inteiro
ano_nascimento = int(input("Em que ano voce nasceu?"))
print("Voce nasceu em",ano_nascimento,"!")

#Float é a variavel que guarda numeros decimais como por exemplo 2.50
preco_produto = float(input("Digite o preco do produto:"))
quantidade = int(input("Quantas quantidades desse produto voce ira levar? "))

total = preco_produto * quantidade
print(f"O valor total da sua compra foi de {total}")