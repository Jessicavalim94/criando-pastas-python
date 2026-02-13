'''
📋 O que o programa deve fazer
Perguntar ao usuário:
Verificar se a pasta já existe:
Se não existir, criar a pasta
Se já existir, mostrar a mensagem:
Mostrar uma mensagem de sucesso caso a pasta seja criada

'''

import os

print("Olá cliente! vamos criar uma pasta")
nome = input("Digite seu nome:")

while True:
    pasta = input("Qual nome deseja para sua pasta?").lower()

    while  pasta == "":
        pasta = input("Nome da pasta não pode estar em branco").lower()
    
    if os.path.exists(pasta):
         print("Essa já existe!")
    
    else:
      os.mkdir(pasta)
      print("Criada com sucesso!!")
        
    repetir = input("Deseja continuar? S ou N:").lower()
    if repetir in ("N, não"):
        print("Encerrando")

        break

   

