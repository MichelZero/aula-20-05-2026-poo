def criar_usuario(nome, administrador=False):
# 'administrador' tem valor padrão
    print(f"Criando usuário: {nome}")
    if administrador:
        print("Status: Administrador")
    else:
        print("Status: Usuário padrão")
        
##########################################

criar_usuario("Ana", True)
criar_usuario("Paulo", False)