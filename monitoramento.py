import dados
import random

def monitora_sensor():
    lista = []
    print(f'{"="*10}MONITORAMENTO DE SENSORES{"="*10}\n\n')

    if len(dados.areas) == 0:
        print('Não foi identificado nenhuma área cadastrada, cadastre na opção 2 primeiro\n')
        return
    
    print('Areas cadastradas: ')
    for i in range(len(dados.areas)):
        print(f'{i+1} - {dados.areas[i]}')
        lista.append(i)

    op = input('\nDigite o número área que deseja monitorar: ')

    try:
        op = int(op) - 1

    except ValueError:
        print('Erro no monitoramento! Identificado caractere diferente do esperado.')
        return
    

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

    print(f'{" "*17}Leitura de {area}\n{"-"*50}\n\
Umidade do solo: {umidade}%            Vibração: {vibracao}')


    if umidade > 80 or vibracao > 6.0:
        dados.alertas.append(f"ALTO - {area} - Umidade: {umidade}% vibracao: {vibracao}")
        print('Nivel:  ***ALTO*** \n>> Verificar imediatamente!')
    
    elif umidade > 55 or vibracao > 3.5:
        dados.alertas.append(f"MEDIO - {area} - Umidade: {umidade}% vibracao: {vibracao}")
        print('Nivel:  ***MEDIO*** \n>> Atenção recomendada!')

    else: 
        print('Nivel:  ***BAIXO*** \n>> Situação normal!')


# Opção 4 — Ver alertas
def ver_alertas():
    print(f'{"="*10}MONITORAMENTO DE SENSORES{"="*10}\n\n')

    if len(dados.alertas)==0:
        print('Nenhum alerta foi gerado ainda, realize monitoramentos na opção 3 para verificar leituras.')
        return 
    
    print(f'Total de alertas {len(dados.alertas)}\n')

    for i in range(len(dados.alertas)):
        print(f'  {i+1}. {dados.alertas[i]}')




if __name__=="__main__":
    monitora_sensor()