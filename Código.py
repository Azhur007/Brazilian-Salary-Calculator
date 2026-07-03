# data: 9/03/2026
# Programador: Arthur
# Atividade avaliativa: Salario final do trabalhador horista
#Bibliotecas
import os

#Cabeçalho
linha="-"*138
tit=r'''░█▀▀░█▀█░█░░░█▀█░█▀▄░▀█▀░█▀█░░░█▀▀░▀█▀░█▀█░█▀█░█░░░░░█▀▄░█▀█░░░▀█▀░█▀▄░█▀█░█▀▄░█▀█░█░░░█░█░█▀█░█▀▄░█▀█░█▀▄░░░█░█░█▀█░█▀▄░▀█▀░█▀▀░▀█▀░█▀█░░
░▀▀█░█▀█░█░░░█▀█░█▀▄░░█░░█░█░░░█▀▀░░█░░█░█░█▀█░█░░░░░█░█░█░█░░░░█░░█▀▄░█▀█░█▀▄░█▀█░█░░░█▀█░█▀█░█░█░█░█░█▀▄░░░█▀█░█░█░█▀▄░░█░░▀▀█░░█░░█▀█░░
░▀▀▀░▀░▀░▀▀▀░▀░▀░▀░▀░▀▀▀░▀▀▀░░░▀░░░▀▀▀░▀░▀░▀░▀░▀▀▀░░░▀▀░░▀▀▀░░░░▀░░▀░▀░▀░▀░▀▀░░▀░▀░▀▀▀░▀░▀░▀░▀░▀▀░░▀▀▀░▀░▀░░░▀░▀░▀▀▀░▀░▀░▀▀▀░▀▀▀░░▀░░▀░▀░░'''

print(linha)
print(tit)
print(linha)
# entrada de dados
# Horas normais
hnor= float(input("Digite as horas normais trabalhadas: "))
# Horas extras
hex = float(input("Digite as horas extras trabalhadas: "))
# Percentual das horas extras
he = float(input("Digite o valor percentual das horas extras: "))
# Valor da hora
vh = float(input("Digite o salário por hora: "))
# Percentual do inss
inss = float(input("Digite o percentual do inss: "))

# Processamento de dados
salario = hnor * vh
aumento = vh * (he / 100)
valor_hora_extra = vh + aumento
pagamento_hex = hex * valor_hora_extra
salario_bruto = salario + pagamento_hex
desconto_inss = salario_bruto * (inss / 100)
salario_liquido = salario_bruto - desconto_inss

# Saida de dados
os.system("cls")
print("\n======= RECIBO DE PAGAMENTO ========")
print(f"Horas normais: {hnor}")
print(f"Horas extras: {hex}")

print("\n------- Valores calculados ---------")
print(f"Salário horas normais: R$ {salario:.2f}")
print(f"Aumento da hora extra: R$ {aumento:.2f}")
print(f"Valor da hora extra: R$ {valor_hora_extra:.2f}")
print(f"Pagamento horas extras: R$ {pagamento_hex:.2f}")

print("\n--------------- Totais -------------")
print(f"Salário bruto: R$ {salario_bruto:.2f}")
print(f"Desconto INSS: R$ {desconto_inss:.2f}")
print(f"Salário líquido: R$ {salario_liquido:.2f}")
print("====================================")
input("Aperte Enter para fechar a aplicação")