#Programa de nivel de água
from colorama import Fore, Style 

#lista de níveis
nivel_reservatorio=["nivel1", "nivel2", "nivel3", "nivel4", "nivel5"] 
def verificar_nivel(nivel):
    if nivel == "nivel1":
        print(Fore.RED + "nível 1: muito baixo - crítico")
    elif nivel == "nivel2":
        print(Fore.YELLOW + "nível 2: baixo - atenção")
    elif nivel == "nivel3":
        print(Fore.GREEN + "nível 3: médio - estável")
    elif nivel == "nivel4":
        print(Fore.CYAN + "nível 4: alto - atenção")
    elif nivel == "nivel5":
        print(Fore.BLUE + "nível 5: muito alto - crítico")
    else:
        print("Nível desconhecido")

print(Style.RESET_ALL)

for nivel in nivel_reservatorio:
    verificar_nivel(nivel)