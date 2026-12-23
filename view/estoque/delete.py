from controller.estoqueController import EstoqueController  

def delete():
    ok, estoque = EstoqueController().readAll()

    if not estoque:
        print("[ALERTA] Nenhum item cadastrado no estoque.")
    
    if ok:
        for item in estoque:
            print("-" * 100)
            print(f"ID: {item['id_estoque']} | Nome: {item['nome']} | Quantidade: {item['quantidade']} | Preço(uni): R${item['preco']} | Total: R${item['preco'] * item['quantidade']} | Criado Em: {item['criado_em']}")
            print("-" * 100)
    else:
        print(f"[ERRO] {estoque}")

    try:
        id = int(input("Digite o ID do item que deseja excluir: ").strip())
        conf = input("Digite EXCLUIR para confirmar as exclusão do item: ").strip()

        ok, msg = EstoqueController().delete(
            id, 
            conf,
        )

        if ok:
            print(f"[SUCESSO] {msg}")
            return
        else:
            print(f"[ERRO] {msg}")
    except ValueError:
        print(f"[ERRO] Valor inválido.")