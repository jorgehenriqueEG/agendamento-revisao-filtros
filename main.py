from datetime import datetime, timedelta

def calcular_revisao(data_instalacao, tipo_filtro):
    intervalos = {'HEPA': 90, 'Carbono': 30, 'Pre': 15}
    dias = intervalos.get(tipo_filtro, 30)
    data_revisao = data_instalacao + timedelta(days=dias)
    return data_revisao

def gerar_relatorio(filtros, data_atual):
    vencidos = []
    for f in filtros:
        data_rev = calcular_revisao(f['instalacao'], f['tipo'])
        if data_rev < data_atual:
            vencidos.append(f['nome'])
    return vencidos

filtros = [
    {'nome': 'Filtro-A', 'tipo': 'HEPA', 'instalacao': datetime(2023, 6, 1)},
    {'nome': 'Filtro-B', 'tipo': 'Carbono', 'instalacao': datetime(2023, 9, 15)},
    {'nome': 'Filtro-C', 'tipo': 'Pre', 'instalacao': datetime(2023, 9, 20)}
]

data_atual = datetime(2023, 10, 1)
resultado = gerar_relatorio(filtros, data_atual)

if resultado:
    print('Filtros vencidos:')
    for nome in resultado:
        print(f'- {nome}')
else:
    print('Nenhum filtro vencido.')