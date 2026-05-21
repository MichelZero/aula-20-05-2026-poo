
def calculo_numero(valor):
  ante = valor - 1
  post = valor + 1
  return ante, post

#########################

num = int(input('informe um valor: '))
receber1, receber2 = calculo_numero(num)
print(f"Número = {num}")
print(f"valor1 = {receber1}")
print(f"valor2 = {receber2}")