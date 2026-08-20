import math
import os

# Função para limpar a tela da porra do terminal tendeu john
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# codigos das cores do baguio
VERDE = "\033[92m"
AMARELO = "\033[93m"
VERMELHO = "\033[91m"
CIANO = "\033[96m"
MAGENTA = "\033[95m"
NEGRITO = "\033[1m"
RESET = "\033[0m"


#o codigo em si pae
while True:
    limpar_tela()
    print(f"{CIANO}===================================================={RESET}")
    print(f"{CIANO}=== {NEGRITO}CALCULADORA DE EQUAÇÃO DO 2º GRAU (BHASKARA){RESET}{CIANO} ==={RESET}")
    print(f"{CIANO}===================================================={RESET}\n")

    a = int(input(f"{AMARELO}Digite o valor de A pia = {RESET}"))
    b = int(input(f"{AMARELO}Digite o valor de B guri = {RESET}"))
    c = int(input(f"{AMARELO}Digite o valor de C pae = {RESET}"))

    delta = (b ** 2) - (4 * a * c)

    print(f"\n{MAGENTA}------------------ PROCESSANDO ------------------{RESET}")
    print("o delta é", f"{VERDE}{delta}{RESET}")

    if a == 0:
        print(f"{VERMELHO}não é uma equação do 2º grau kraio (a não pode ser 0){RESET}")
    elif delta < 0:
        print(f"{VERMELHO}não existe raiz real para delta negativo tlg{RESET}")
    else:
        raiz = math.sqrt(delta)
        b1 = -(b)
        b3 = 2 * a
        x1 = (b1 + raiz) / b3
        x2 = (b1 - raiz) / b3

        print("raiz é", f"{VERDE}{raiz}{RESET}")
        print("o -b então fica", '""-""(', b, ')"" assim', f"{VERDE}{b1}{RESET}")
        print("x1 (usando+)", b1, "+", raiz, "dividido por", b3, "o resultado é esse:", f"{VERDE}{x1}{RESET}")
        print("x2 (usando-)", b1, "-", raiz, "dividido por", b3, "e o resultado é esse:", f"{VERDE}{x2}{RESET}")
        print("final =", f"{VERDE}{{{x1}, {x2}}}{RESET}")

    print(f"{MAGENTA}-------------------------------------------------{RESET}\n")
    
    opcao = input(f"{AMARELO}Pressione ENTER para continuar ou digite 's' para sair: {RESET}")
    if opcao.lower() == 's':
        print(f"\n{CIANO}adeus betinha!{RESET}\n")
        break

#é o especialista n tem jeito