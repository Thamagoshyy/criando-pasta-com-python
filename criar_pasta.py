# importar a biblioteca 'os', que permite intragir com o sistema operacional
import os

nome_pasta = 'meus_alunos'

# criar a pasta usando o 'os'
os.makedirs(nome_pasta, exist_ok=True)

# criar um arquivo dentro da pasta 'meus_alunos'
arquivo = os.path.join(nome_pasta, 'arquivo.txt')

with open(arquivo, 'w', encoding='utf-8') as file:
    file.white("Hello World!!")