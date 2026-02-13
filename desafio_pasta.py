import os

nome_cliente = input("Digite seu nome: ")
nome_pasta = input("Digite o nome da pasta: ").strip().lower()

if os.path.exists(nome_pasta):
      print(nome_cliente,", Pasta já existe!!")

else:
      os.mkdir(nome_pasta)
      print(nome_cliente, " Pasta criada com sucesso!")

nome_arquivo = input("Digite o nome do arquivo: ")
caminho_arquivo = os.path.join(nome_pasta, nome_arquivo + ".txt")

if os.path.exists(caminho_arquivo):
    print('O arquivo já existe dentro da pasta, tente novamente!!')
else:
     with open(caminho_arquivo, "w") as arquivo:
         arquivo.write("Arquivo criado com sucesso!")
     print(nome_cliente, ", Arquivo criado com sucesso!!")