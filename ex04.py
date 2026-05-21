# autor: Michel
# data: 20/05/2026

# Exemplo de função com parâmetro padrão 


def saudacao_personalizadoP(nome, periodo = "dia"):
  if (periodo == "dia"):
    print(f"Bom {periodo}, {nome}")
  elif (periodo == "tarde"):
    print(f"Boa {periodo}, {nome}")
  elif (periodo == "noite"):
    print(f"Boa {periodo}, {nome}")
  else:
    print("não teve saudação!")
    
# função - retorna valor para ser utilizado posteriormente
def saudacao_personalizadoF(nome, periodo = "dia"):
  if (periodo == "dia"):
    return f"Bom {periodo}, {nome}"
  elif (periodo == "tarde"):
    return (f"Boa {periodo}, {nome}")
  elif (periodo == "noite"):
    return (f"Boa {periodo}, {nome}")
  else:
    return ("não teve saudação!")
    
################################################3

saudacao_personalizadoP("Davi", "dia")
receber = saudacao_personalizadoF("João", "tarde")
print(receber)