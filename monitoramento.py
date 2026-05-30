import dados
import random
import os

def monitora_sensor():
    """Função usada para simulação de monitoramento das infraestruturas com valores randomicos. Validação de infraestruturas cadastradas e uso de try\catch(Except) para validação de input"""

    print(f'{"="*10}MONITORAMENTO DE SENSORES{"="*10}\n\n')

    lista = []

    #Validação de infraestrutuas
    if len(dados.areas) == 0:
        print('Não foi identificado nenhuma área cadastrada, cadastre na opção 2 primeiro\n')
        return
    
    #Listagem de areas cadastradas
    print('Areas cadastradas: ')
    for i in range(len(dados.areas)):
        print(f'{i+1} - {dados.areas[i]}')
        lista.append(i)

    op = input('\nDigite o número área que deseja monitorar: ')

    #Validação de input
    try:
        op = int(op) - 1

    except ValueError:
        print('Erro no monitoramento! Identificado caractere diferente do esperado.')
        return
    
    #Segunda validação de input
    if op not in lista:
        print('Número de área não encontrado, favor digite um número dentro do intervalo.')
        return


    # Simula leitura dos sensores
    area = dados.areas[op]
    umidade = round(random.uniform(10.0, 95.0), 1)
    vibracao = round(random.uniform(0.0, 8.0), 2)

    dados.monitoramentos.append({
        "area":area,
        "umidade":umidade,
        "vibracao":vibracao
    })
    
    dados.umidades.append(umidade)
    dados.vibracoes.append(vibracao)

    os.system('cls')
    #Mostra no terminal leitura simulada
    print(f'{" "*17}Leitura de {area}\n{"-"*50}\n\
Umidade do solo: {umidade}%            Vibração: {vibracao}')

    #Calcula nível de 'perigo' de cada monitoramento
    if umidade > 80 or vibracao > 6.0:
        dados.alertas.append(f"ALTO - {area} - Umidade: {umidade}% vibracao: {vibracao}")
        print('Nivel:  ***ALTO*** \n>> Verificar imediatamente!')
    
    elif umidade > 55 or vibracao > 3.5:
        dados.alertas.append(f"MEDIO - {area} - Umidade: {umidade}% vibracao: {vibracao}")
        print('Nivel:  ***MEDIO*** \n>> Atenção recomendada!')

    else: 
        print('Nivel:  ***BAIXO*** \n>> Situação normal!')


def ver_alertas():
    """Função utilizada para listar alertas inseridos no monitoramento"""
    print(f'{"="*10}LISTAGEM DE ALERTAS{"="*10}\n\n')

    #Valida se existe algum alerta
    if len(dados.alertas)==0:
        print('Nenhum alerta foi gerado ainda, realize monitoramentos na opção 3 para verificar leituras.')
        return 
    
    #Lista alertas
    print(f'Total de alertas {len(dados.alertas)}\n')
    for i in range(len(dados.alertas)):
        print(f'  {i+1}. {dados.alertas[i]}')




