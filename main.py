
#Modulos importados
from infraestrutura import cadastrar, listar_infraestrutura
from monitoramento import monitora_sensor
from monitoramento import monitora_sensor, ver_alertas
from relatorio import gerador_relatorio


import os
import sys
import time
 
#Lista constante, usada para validação de opção escolhida no menu
OPCOES = ['1','2','3','4','5','6','7']
 
#Função main
def main():
    voltar('Iniciando sistema',0)

    while True:

        op = menu()
 
        os.system('cls')
 
        if op in OPCOES:

            if op == '0':
                voltar(action='Finalizando', flag=0)
                break
 
            if op == '1':
                print(f'{" "*25}{"-"*10}SOBRE O INFRAWATCH{"-"*10}\n\n')
                
                print(sobre())
                voltar(action='Retornando',flag=1)
 
            if op == '2':
                cadastrar()
                voltar(action='Retornando',flag=0)
           
            if op == '3':
                monitora_sensor()
                voltar(action='Retornando',flag=1)

           
            if op == '4':
                ver_alertas()
                voltar(action='Retornando',flag=1)
 
            if op == '5':
                gerador_relatorio()
                voltar(action='Retornando',flag=1)
                
 
            if op == '6':
                listar_infraestrutura()
                voltar(action='Retornando',flag=1)
                

        else:
            print('Opção escolhida não foi encontrada, digite novamente')
            voltar(action='Retornando',flag=1)
           

    print('Obrigado por utilizar o InfraWatch. Conectando inovação espacial, inteligência de dados e sustentabilidade para proteger o futuro dos nossos recursos hídricos. ')           

 
       
      
def menu() -> str:
    """Função utilizada para mostrar o menu no terminal, retorna input de item selecionado pelo usuário"""
    print(f"""
    {'='*20}InfraWatch{'='*20}
    1 - Sobre o projeto
    2 - Cadastrar infraestrutura
    3 - Monitorar sensores
    4 - Emitir Alertas
    5 - Gerar relatórios
    6 - Listar Infraestrutura
    0 - Encerrar sistema
    {'='*50}
    """)
 
    flag = input('Digite qual opção deseja selecionar: ')
 
    return flag

 
def voltar(action,flag):
    """Função utilizada para tela de carregamento, recebe o argumento de ação necessária """
    if flag == 1:
        input('\nPressione ENTER para retornar ao MENU\n')

    os.system('cls')

    for _ in range(3):
        for pontos in range(4):
            sys.stdout.write(f'\r{action}{"." * pontos}')
            time.sleep(0.3)
    os.system('cls')
 
def sobre():
    return 'Vazamentos subterrâneos causam desperdícios, prejuízos e podem comprometer a infraestrutura hídrica. O InfraWatch utiliza sensores inteligentes e dados ambientais orbitais para identificar sinais de risco e auxiliar na detecção precoce de possíveis vazamentos. Assim, conectamos tecnologia espacial à preservação dos recursos hídricos e à prevenção de problemas.'
 
if __name__=="__main__":
    main()