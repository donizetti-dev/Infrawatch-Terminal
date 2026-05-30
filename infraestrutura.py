import dados

def cadastrar():
    print(f'{"-"*10}CADASTRO DE NOVA AREA{"-"*10}')

    nome = input('Digite qual área deseja cadastrar: ')

    if len(nome)<=0:
        print('Nome inválido! O área digitada deve ter ao menos um caractere.')
        return
    
    dados.areas.append(nome)

    print(f'Área {nome} inserida com sucesso!')

def listar_infraestrutura():
    print(f'{"-"*10}LISTA DE INFRAESTRUTURAS{"-"*10}\n\n')

    if len(dados.areas) == 0:
        print('Nenhuma estrutura encontrada, cadastre na opção 2.')

    for i in range(len(dados.areas)):
        print(f'  --  {i+1} {dados.areas[i]}')
