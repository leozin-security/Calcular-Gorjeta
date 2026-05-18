import os 

def calcular_a_gorjeta ():
        try:
            valor_inicial = int(input("Digite o valor inicial: "))
            valor_porcetagem = int(input("Digite a porcentagem de gorjeta: "))
            gorjeta = (valor_porcetagem/100)*valor_inicial
            valor_a_pagar = gorjeta + valor_inicial
            print(f"Valor da gojeta: {gorjeta}")
            print(f"Total a pagar: {valor_a_pagar}")
        except Exception as erro:
            print ("Ocorreu um erro inerperado! ")

while True:
     print("===ESCOLHA UMA OPÇÃO===")
     print("1 - CALCULAR A GORJETA")
     print("2 - SAIR DO PROGRAMA")
     escolha = input("Escolha uma dessas opções:")
     if escolha == "1":
          calcular_a_gorjeta()
          break
     elif escolha == "2":
          print(">>>SAINDO DO PROGRAMA...")
          break
     else:
          print("COMANDO INCORRETO!")   
