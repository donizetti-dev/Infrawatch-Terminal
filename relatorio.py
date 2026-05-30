import dados
import sys
import time
import os

def gerador_relatorio():
    print(f'{"="*10}GERADOR DE RELATÓRIOS{"="*10}\n\n')

    for _ in range(3):
        for pontos in range(4):
            sys.stdout.write(f'\rGerando relatório{"." * pontos}')
            sys.stdout.flush()
            time.sleep(0.4)
    os.system('cls')

    print(f'{"*"*30}GERADOR DE RELATÓRIOS{"*"*30}')

    print(f'{"-"*30}CADASTROS{"-"*30}')
    for i in dados.areas:
        print(f'{i+1} - {dados.areas[i]}\n')


    print(f'{"-"*30}MONITORAMENTOS{"-"*30}')
    for monitoramento in dados.monitoramentos:

        for chave,valor in monitoramento:
            print(f'{chave}    | {valor}\n')
        print('-'*10)
    
    print(f'{"-"*30}ALERTAS{"-"*30}')
    for i in range(len(dados.alertas)):
        print(f'{i} - {dados.alertas[i]}\n')




