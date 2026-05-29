from sobre import descricao

import os
import sys
import time
 
OPCOES = ['1','2','3','4','5','6','7']
 

def main():
    while True:
        op = menu()
 
        os.system('cls')
 
        if op in OPCOES:
            if op == '0':
                ...
 
            if op == '1':
                descricao()
                voltar()
 
            if op == '2':
                ...
           
            if op == '3':
                ...
           
            if op == '4':
                ...
 
            if op == '5':
                ...
 
            if op == '6':
                ...
 
 
       
      
def menu() -> str:
    print(f"""
    {'='*20}InfraWatch{'='*20}
    1 - Sobre o projeto
    2 - Cadastrar infraestrutura
    3 - Monitorar sensores
    4 - Emitir Alertas
    5 -  Gerar relatórios
    6 - Listar Infraestrutura
    0 - Encerrar sistema
    {'='*50}
    """)
 
    flag = input('Digite qual opção deseja selecionar: ')
 
    return flag

 
def voltar():
    input('\nPressione ENTER para retornar ao MENU\n')

    os.system('cls')
    for _ in range(3):
        for pontos in range(4):
            sys.stdout.write(f'\rRetornando{"." * pontos}')
            # sys.stdout.flush()
            time.sleep(0.4)
    os.system('cls')
    # print("\nConcluído!\n")
 
 
 
if __name__=="__main__":
    main()