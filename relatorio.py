import dados
import sys
import time
import os

def gerador_relatorio():
    """Função usada para listagem de dados realizados até o momento"""
    print(f'{"="*10}GERADOR DE RELATÓRIOS{"="*10}\n\n')


    for _ in range(3):
        for pontos in range(4):
            sys.stdout.write(f'\rGerando relatório{"." * pontos}')
            sys.stdout.flush()
            time.sleep(0.4)
    os.system('cls')

    print(f'{"*"*30}GERADOR DE RELATÓRIOS{"*"*30}')

    print(f'{"-"*30}CADASTROS{"-"*30}')
    for i in range(len(dados.areas)):
        print(f'{i+1} - {dados.areas[i]}')


    print(f'{"-"*30}MONITORAMENTOS{"-"*30}')
    for monitoramento in dados.monitoramentos:

        for chave,valor in monitoramento.items():
            print(f'{chave} -> {valor}')
        print('-'*20)
    
    print(f'{"-"*30}ALERTAS{"-"*30}')
    for i in range(len(dados.alertas)):
        print(f'{i} - {dados.alertas[i]}')




