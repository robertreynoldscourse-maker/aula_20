import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt

# Obtendo os dados com PANDAS

try:
    print('Obtendo os dados...')
    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # iso-8859-1 | utf-8 | latin1 | cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep = ';', encoding = 'iso-8859-1')
    
    # Delimitar as variáveis
    df_roubo_vehiculo = df_ocorrencias[['munic', 'roubo_veiculo']]

    # Agrupando e quantificando as variáveis quantitativas
    df_roubo_vehiculo = df_roubo_vehiculo.groupby('munic', as_index=False)['roubo_veiculo'].sum()

    # Ordenando em decrescente:
    df_roubo_vehiculo = df_roubo_vehiculo.sort_values(by='roubo_veiculo', ascending=False)

    print(df_roubo_vehiculo)



    #print(df_ocorrencias)

except Exception as e:
    print(f'Erro ao obter os dados: {e}')

# Obtendo informações com NUMPY
try:
    print('Obtendo informações a cerca dos roubos de veiculos... ')
    array_roubo_veiculo = np.array(df_roubo_vehiculo['roubo_veiculo'])

    media_roubo_veiculo = np.mean(array_roubo_veiculo)
    mediana_roubo_veiculo = np.median(array_roubo_veiculo)
    distancia = abs((media_roubo_veiculo - mediana_roubo_veiculo) / mediana_roubo_veiculo * 100) # *100 para ter em porcentagem

    print('\nMEDIDAS DE TENDÊNCIA CENTRAL')
    print(40*'=')
    print(f'A media é : {media_roubo_veiculo:.2f}')
    print(f'A mediana é : {mediana_roubo_veiculo:.2f}')
    print(f'Distância entre a media e mediana: {distancia:.2f}%')
    ## Distancia entre 0 e 10, a tendencia é simétrica
    ## Distancia entre 10 e 25, a tendencia é simétrica moderado, a media pode estar sofrendo influencia dos extremos
    ### a media ainda pode ser utilizado como medida central representativa.
    ## Distancia maior a 25, a tendencia é asimétrica (dados altamente heterogéneos)
    ### a media não é uma medida central representativa (confiável) porque os dados são completamente asimétricos.
    
    ## Obtendo os quartis
    print('\nMEDIDAS DE POSIÇÃO')
    print(40*'=')
    q1 = np.quantile(array_roubo_veiculo, 0.25)
    print(f'Primer quartil: {q1:.2f}')
    q2 = np.quantile(array_roubo_veiculo, 0.5)
    print(f'Segundo quartil: {q2:.2f}')
    q3 = np.quantile(array_roubo_veiculo, 0.75)
    print(f'Terceiro quartil: {q3:.2f}')

 


except Exception as e:
    print(f'Erro ao calcular as informações... ')

########caso o git não queira subir a gente tem que digitar o seguinte comando
    ## depois de git init sempre digitar
    ## git pull origin main 

#MEDIDAS DE DISPERSÃO E AMPLITUDE TOTAL
try:
    # Amplitude Total, medida que ajuda a determinar se se tem dados simétricos
    # Amplitude Total = maior_valor - menor_valor
    # Quanto mais próximo de zero, maior a homogeneidade dos dados
    # Se for igual a 0, todos os dados são iguais
    # Quanto mais próximo do maior valor, maior a dispersão
    maximo = np.max(array_roubo_veiculo)
    minimo = np.min(array_roubo_veiculo)
    amplitude = maximo - minimo
    print('\nMEDIDAS DE DISPERSÃO')
    print(40*'=')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude Total: {amplitude}')
    # Descobrindo o IQR
    #IQR = q3 - q1
except Exception as e:
    print(f'Erro ao calcular Medida de dispersão {e}')


#OUTLIERS
try:
    #IQR (Intervalo Interquartil)
    #É a amplitude dos 50% dos dados mais centrais
    # Descobrindo o IQR
    # IQR = q3 - q1
    # Ele ignora os valores mais extremos, é dizer, o máximo e
    # mínimo ficam fora do analise por enquanto
    # Não sofre influência dos extremos 
    # Pergunta: os dados tem que estar ordenados, porque assim pode ser que tenha outliers no meio dos dados
    # Quanto mais próximo de zero, mior a homogeneidade dos dados
    # Se for igual a zero os dados são iguais
    # Quanto mais próximo do q3, maior a dispersão
    iqr = q3 - q1 #969.5
    print(f'iqr: {iqr}')
    # Limite inferior
    limite_inferior = q1 - (1.5 * iqr)
    # Limite superior
    limite_superior = q3 + (1.5 * iqr)
    print('\nLimites')
    print(f'Limite inferior: {limite_inferior}')
    print(f'Limite superior: {limite_superior}')
    # Outliers
    print(40*'=')
    print('\nOUTLIERS SUPERIORES')
    df_roubo_vehiculo_outlier_superiores = df_roubo_vehiculo[df_roubo_vehiculo['roubo_veiculo'] > limite_superior]
    if len(df_roubo_vehiculo_outlier_superiores) == 0:
        print('\nNão tem Outliers superiores.')
    else:
        print('\nOutliers Superiores')
        print(df_roubo_vehiculo_outlier_superiores) #sort.values

    print(40*'=')
    print('\nOUTLIERS INFERIORES')
    df_roubo_vehiculo_outlier_inferiores = df_roubo_vehiculo[df_roubo_vehiculo['roubo_veiculo'] < limite_inferior]
    if df_roubo_vehiculo_outlier_inferiores.empty:
        print('\nNão tem outliers inferiores!')
    else:    
        print('\nOutliers inferiores')
        print(df_roubo_vehiculo_outlier_inferiores)

    print('\nMedidas: ')
    print(40*'=')
    print(f'Mínimo: {minimo}')
    print(f'Limite inferior: {limite_inferior}')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')
    print(f'IQR: {iqr}')
    print(f'Limite Superior: {limite_superior}')
    print(f'Máximo: {maximo}')
   
except Exception as e:
    print(f'Erro ao calcular Outliers {e}')


# MATPLOTLIB - VISUALIZAÇÃO DE DADOS
try:
    # Mostrando cidade com maiores roubos
    plt.figure(figsize=(16,8))
    df_roubo_vehiculo_outlier_superiores = (
        df_roubo_vehiculo_outlier_superiores.sort_values(by='roubo_veiculo', 
        ascending=True)
        .head(10)
        )
    plt.barh(
        df_roubo_vehiculo_outlier_superiores['munic'],#.head(5), 
        df_roubo_vehiculo_outlier_superiores['roubo_veiculo'])#.head(5)) #barh
    plt.xticks(rotation=45, ha='right')
    plt.title('Municípios com Outliers Superiores em Roubo de Veículos')#, fontsize=14, fontweight='bold', pad=15)
    plt.show()   

except Exception as e:
    print(f'Erro ao plotar gráfico: {e}')
