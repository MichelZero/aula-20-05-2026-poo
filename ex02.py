# autor: Michel
# data: 20/05/2026

# Exemplo de função com parâmetro padrão com erro na definição da função
# O parâmetro com valor padrão deve ser declarado após os parâmetros sem valor padrão

def criar_usuario(nome = "Ana", administrador = False): # erro 
    print(f"Criando usuário: {nome}")
    if administrador:
        print("Status: Administrador")
    else:
        print("Status: Usuário padrão")