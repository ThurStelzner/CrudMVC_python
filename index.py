from view import cadastro

while True:
    print("---menu---")
    print("1. cadastrar")

    r = input("opção: ")

    if r == "1":
        cadastro.cadastro()