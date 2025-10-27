import pandas as pd
import numpy as np
import gspread 
from oauth2client.service_account import ServiceAccountCredentials
import calendar
import streamlit as st
import altair as alt

filename = "gifted-loader-475111-a5-b1d344067dae.json"

scopes = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive",
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    filename=filename,
    scopes=scopes
    )

client = gspread.authorize(creds)
print(client)

#acesso a planilha:
planilha_completa = client.open(
    title="Contas Apto 22",
    folder_id="1-MlyZG7m0ZpONIo_BlKmAMjTEArslseE",  # O ID da pasta do Drive depois do "folder/..." vai aqui (pegar do link)
    )

worksheets = planilha_completa.worksheets() #Acessa todas as abas da planilha:
num_worksheets = len(worksheets) #Conta quantas abas tem na planilha

tabela_total = np.array([])

tabela_cond = np.array([])
tabela_energia = np.array([])
tabela_clarotv = np.array([])
tabela_net = np.array([])
tabela_iptu = np.array([])
tabela_gas = np.array([])
tabela_ipva = np.array([])

tabela_contas = np.array([])
tabela_meses = np.array([])
tabela_valores = np.array([])

#Loop de leitura das abas do Google Sheets------------------------------------------------
for i in range(num_worksheets): 

    planilha = planilha_completa.get_worksheet(i) #seleciona a aba X
    dados = planilha.get_all_records() #pega todos os dados da aba selecionada

    df = pd.DataFrame(dados) #cria tabela com os dados

    #df = df.set_index('CONTAS FIXAS\nAPTO 22')#seta a coluna CONTAS para ser a primeira
    df = df.drop(['STATUS','DIA'], axis=1) #exclui as colunas de STATUS e DIA
    
    tabela_contas = np.append(tabela_contas, df['CONTAS FIXAS\nAPTO 22'].to_numpy())
    tabela_valores = np.append(tabela_valores, df['VALOR'].to_numpy())
    tabela_meses = np.append(tabela_meses, df['MES'].to_numpy())

    tabela_total = np.append(tabela_total,df.loc[0,'TOTAL'] ) #pega somente o valor da linha desejada 
    tabela_cond = np.append(tabela_cond,df.loc[0,'VALOR'] ) #pega somente o valor da linha desejada   
    tabela_energia = np.append(tabela_energia,df.loc[1,'VALOR']) #pega somente o valor da linha desejada    
    tabela_clarotv = np.append(tabela_clarotv,df.loc[2,'VALOR']) #pega somente o valor da linha desejada
    tabela_net = np.append(tabela_net,df.loc[3,'VALOR']) #pega somente o valor da linha desejada
    tabela_iptu = np.append(tabela_iptu,df.loc[4,'VALOR']) #pega somente o valor da linha desejada
    tabela_gas = np.append(tabela_gas,df.loc[5,'VALOR']) #pega somente o valor da linha desejada
    

    month_abbr = calendar.month_abbr[1:]#vector dos meses do ano.
    
    if 6 in df.index:
        tabela_ipva = np.append(tabela_ipva, df.loc[6,'VALOR']) #pega somente o valor da linha desejada
    else:
        tabela_ipva = np.append(tabela_ipva, 0)

tabela_meses[tabela_meses == 'JANEIRO'] = 1
tabela_meses[tabela_meses == 'FEVEREIRO'] = 2
tabela_meses[tabela_meses == 'MARÇO'] = 3
tabela_meses[tabela_meses == 'ABRIL'] = 4
tabela_meses[tabela_meses == 'MAIO'] = 5
tabela_meses[tabela_meses == 'JUNHO'] = 6
tabela_meses[tabela_meses == 'JULHO'] = 7
tabela_meses[tabela_meses == 'AGOSTO'] = 8
tabela_meses[tabela_meses == 'SETEMBRO'] = 9
tabela_meses[tabela_meses == 'OUTUBRO'] = 10
tabela_meses[tabela_meses == 'NOVEMBRO'] = 11
tabela_meses[tabela_meses == 'DEZEMBRO'] = 12


#Conversao do vetor dos meses para pd.datetime para o StreamLit-----------------------------
month_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
year = 2025

# Create a list of strings in 'YYYY-MM-DD' format (e.g., '2023-01-01')
date_strings = [f"{year}-{month:02d}-01" for month in month_numbers] # You can choose any day of the month, here we use '01'
datetime_index = pd.to_datetime(date_strings) # Convert the list of strings to a DatetimeIndex

date_strings2 = [f"{year}-{month:02d}-01" for month in tabela_meses] # You can choose any day of the month, here we use '01'
datetime_index2 = pd.to_datetime(date_strings2) # Convert the list of strings to a DatetimeIndex


#---------------------------------------Gráficos---------------------------------------------------
#titulo da pagina 
st.write("""
### Dashboard Contas Apto 22 - Reserva Bairro Brasil
""")

#SOMA--------------------------------------------------------------------------------

# Sample data in long format (preferred by Altair)
dataX = pd.DataFrame({
    'Meses': tabela_meses,
    'Contas': tabela_contas,
    'Valor': tabela_valores
})


# Create the Altair chart object
chartX = alt.Chart(dataX).mark_bar(size=15).encode(
    # X-axis: The main category for each bar
    x=alt.X('Meses:N', title='Meses do ano',axis=alt.Axis(labelAngle=0)), 
    
    # Y-axis: The quantitative Valor (summing automatically for stacking)
    y=alt.Y('sum(Valor):Q',stack='zero', title='Valor Total'), 
    
    # Color: The sub-category to stack within each bar
    color=alt.Color('Contas:N', title='Contas'),
    
    # Tooltip for interactivity
    tooltip=['Meses', 'Contas', 'Valor']
).properties(
    title='Somatória das contas por mês'
)

total_sums = dataX.groupby('Meses')['Valor'].sum().reset_index()

text_layer = alt.Chart(total_sums).mark_text(
    align='center',
    baseline='bottom',
    dy=-5, # Adjust vertical position
    color='black'
).encode(
    x=alt.X('Meses:N'),
    y=alt.Y('Valor:Q', title=''), # Use the calculated total value
    text=alt.Text('Valor:Q', format='.0f')
)

# Combine the layers
combined_chart = chartX + text_layer

# Display in Streamlit
st.altair_chart(combined_chart, use_container_width=None,theme="streamlit")


# Energia Elétrica ---------------------------------------------------------------------------------
x_axis = datetime_index
y_axis = tabela_energia

#cria a tabela
#data2 = {'Meses do ano': x_axis2,'R$': y_axis2} #cria um vetor com duas colunas x e y 
df = pd.DataFrame({
    'Meses': x_axis,'R$': y_axis
})

#Gráfico:
chart = alt.Chart(df).mark_bar(size=15,color='blue').encode(
    x='Meses',
    y='R$'
)

# Create the text layer to display values
text_layer = alt.Chart(df).mark_text(
    align='center',
    baseline='middle',
    dy=-10  # Adjust vertical position of text
).encode(
    x='Meses',
    y='R$',
    text=alt.Text('R$', format='.0f'),  # Display 'Value' with no decimal places
    color=alt.value('black')  # Set text color
)

# Combine the bar chart and text layer
final_chart = alt.layer(chart, text_layer).properties(
    title='Energia Elétrica'
)
st.altair_chart(final_chart)

