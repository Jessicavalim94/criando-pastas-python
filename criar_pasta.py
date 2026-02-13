# Criando pastas
# Importar dados do sistema, 'os' permite interagir com o sistema operacional

import os

Nome_pasta = "meus alunos"

# Criando a pasta 'os'

os.makedirs(nome_pasta, exist_ok =True)

# Criando arquivos dentro de uma pasta

arquivo= os.path.join(nome_pasta, 'arquivo.txt')

with open(arquivo, 'w' , encoding= "utf-8") as file:
    file.write("Hello World !!")