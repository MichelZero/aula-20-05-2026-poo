def criar_usuario(nome = "Ana", administrador): # erro 
    print(f"Criando usuário: {nome}")
    if administrador:
        print("Status: Administrador")
    else:
        print("Status: Usuário padrão")