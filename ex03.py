# autor: Michel
# data: 20/05/2026

# Exemplo de função com 2 parâmetros.

# procedimento - não retorna valor
def calcula_area_retanguloP(base, altura):
  area = base * altura
  print(f"AreaP = {area}")
  
# função - retorna valor para ser utilizado posteriormente
def calcula_area_retanguloF(base, altura):
  area = base * altura
  return area

########################################

receber = calcula_area_retanguloF(4, 8)
print(f"areaF = {receber}")

calcula_area_retanguloP(4,8)