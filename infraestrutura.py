import dados
import os

def cadastrar():
    """Função usada para cadastro de novas infraestruturas, adicionando valores na lista 'areas' com validação de quantidade de caracteres do input"""
    print(f'{"-"*10}CADASTRO DE NOVA AREA{"-"*10}')

    while True:
        nome = input('Digite qual área deseja cadastrar: ')

        #Validação de input
        if len(nome)<=0:
            print('Nome inválido! O área digitada deve ter ao menos um caractere.')
            return
        
        #append de lista
        dados.areas.append(nome)

        print(f'Área {nome} inserida com sucesso!')

        op = input('Deseja cadastrar outra área? (y/n): ').lower()

        os.system('cls')

        if op == 'y':
            continue
        
        break


def listar_infraestrutura():
    """Função usada para listar infraestruturas cadastradas, com uso de loop for para listagem e validação de quantidade de areas"""
    print(f'{"-"*10}LISTA DE INFRAESTRUTURAS{"-"*10}\n\n')

    #Valida se quantidade é maior que 0
    if len(dados.areas) == 0:
        print('Nenhuma estrutura encontrada, cadastre na opção 2.')

    #Lista infraestruturas
    for i in range(len(dados.areas)):
        print(f'  --  {i+1} {dados.areas[i]}')
