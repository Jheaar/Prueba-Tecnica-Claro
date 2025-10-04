import pandas as pd
import os
import numpy as np

ruta = r'C:\Users\Usuario\OneDrive\Escritorio\Claro Prueba Tecnica\Base_clientes_con_dscto.xlsx'
df_ = pd.read_excel(ruta, engine='openpyxl')

df = df_.copy()

df_.dropna(inplace=True)

df_ = df_[df_['CUSTOMER_ID'].apply(lambda x: str(x).isdigit())]
df_ = df_[df_['SNCODE'].apply(lambda x: str(x).isdigit())]

df_['CUSTOMER_ID'] = pd.to_numeric(df_['CUSTOMER_ID'], errors='coerce').astype('Int64')
df_['SNCODE'] = pd.to_numeric(df_['SNCODE'], errors='coerce').astype('Int64')

columns = [
    'EMISION',
    'CUSTOMER_ID',
    'SNCODE',
    'PLAN',
    'SERVICIO',
    'CF_REG',
    'DSCTO'
]

df_ = df_[columns]
#print(df.head())
print(df_.head())