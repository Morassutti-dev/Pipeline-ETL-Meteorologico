import pandas as pd
import json
from pathlib import Path

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

path_name = Path(__file__).parent / 'data/weather_data.json'
columns_names_to_drop = ['location.localtime_epoch','current.gti','current.dni']
columns_names_to_rename = {
        "name": "Nome",
        "region": "Região",
        "country": "País",
        "lat": "Latitude",
        "lon": "Longitude",
        "tz_id": "Fuso Horário",
        "localtime": "Horário Local"
}

columns_to_normalize_datetime = ['location.localtime']

def create_dataframe(path_name:str) -> pd.DataFrame:
  path = path_name

  if not path.exists():
    raise FileNotFoundError(f"O arquivo {path} não foi encontrado.")
  
  with open(path, 'r') as f:
    data = json.load(f)

    df = pd.json_normalize(data)
  return df

def drop_columns(df: pd.DataFrame, columns_names:list[str]) -> pd.DataFrame:
    logging.info(f"\n→ Removendo colunas: {columns_names}")
    df = df.drop(columns=columns_names)
    logging.info(f"✓ Colunas removidas - {len(df.columns)} colunas restantes")
    return df 

def rename_columns(df: pd.DataFrame, columns_names:dict[str, str]) -> pd.DataFrame:
    logging.info(f"\n→ Renomeando {len(columns_names)} colunas...")
    df = df.rename(columns=columns_names)
    logging.info("✓ Colunas renomeadas")
    return df 

def normalize_datetime_columns(df: pd.DataFrame, columns_names:list[str]) -> pd.DataFrame:
    logging.info(f"\n→ Convertendo colunas para datetime: {columns_names}")
    for name in columns_names:
        df[name] = pd.to_datetime(df[name], unit='s', utc=True).dt.tz_convert('America/Sao_Paulo')
    logging.info("✓ Colunas convertidas para datetime\n")    
    return df

def data_transformations():
    print("\n Iniciando transformações")
    df = create_dataframe(path_name)
    df = drop_columns(df, columns_names_to_drop)
    df = rename_columns(df, columns_names_to_rename)
    df = normalize_datetime_columns(df, columns_to_normalize_datetime)
    logging.info("✓ Transformações concluídas\n")
    return df