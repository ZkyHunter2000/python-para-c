mensagem = "Ola, isso veio do Python!"

arquivo = open("dados.txt", "w")

arquivo.write(mensagem)

arquivo.close()

print("Mensagem enviada.")
