import dados

def cadastrar():
    print(f'{"-"*10}CADASTRO DE NOVA AREA{"-"*10}')

    nome = input('Digite qual área deseja cadastrar: ')

    if len(nome)<=0:
        print('Nome inválido! O área digitada deve ter ao menos um caractere.')
        return
    
    dados.areas.append(nome)

    print(f'Área {nome} inserida com sucesso!')
