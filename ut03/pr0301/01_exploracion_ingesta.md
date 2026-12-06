```python
%pip install boto3
```

    Collecting boto3
      Downloading boto3-1.44.18-py3-none-any.whl.metadata (7.6 kB)
    Collecting botocore<1.45.0,>=1.44.18 (from boto3)
      Downloading botocore-1.44.18-py3-none-any.whl.metadata (5.6 kB)
    Collecting jmespath<2.0.0,>=0.7.1 (from boto3)
      Downloading jmespath-1.1.0-py3-none-any.whl.metadata (7.6 kB)
    Collecting s3transfer<0.20.0,>=0.19.0 (from boto3)
      Downloading s3transfer-0.19.3-py3-none-any.whl.metadata (1.7 kB)
    Requirement already satisfied: python-dateutil<3.0.0,>=2.1 in /opt/conda/lib/python3.11/site-packages (from botocore<1.45.0,>=1.44.18->boto3) (2.8.2)
    Requirement already satisfied: urllib3!=2.2.0,<3,>=1.25.4 in /opt/conda/lib/python3.11/site-packages (from botocore<1.45.0,>=1.44.18->boto3) (2.0.7)
    Requirement already satisfied: six>=1.5 in /opt/conda/lib/python3.11/site-packages (from python-dateutil<3.0.0,>=2.1->botocore<1.45.0,>=1.44.18->boto3) (1.16.0)
    Downloading boto3-1.44.18-py3-none-any.whl (140 kB)
    [2K   [90m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[0m [32m140.6/140.6 kB[0m [31m5.2 MB/s[0m eta [36m0:00:00[0m
    [?25hDownloading botocore-1.44.18-py3-none-any.whl (17.5 MB)
    [2K   [90m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[0m [32m17.5/17.5 MB[0m [31m16.4 MB/s[0m eta [36m0:00:00[0m00:01[0m00:01[0m
    [?25hDownloading jmespath-1.1.0-py3-none-any.whl (20 kB)
    Downloading s3transfer-0.19.3-py3-none-any.whl (90 kB)
    [2K   [90m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[0m [32m90.3/90.3 kB[0m [31m7.6 MB/s[0m eta [36m0:00:00[0m
    [?25hInstalling collected packages: jmespath, botocore, s3transfer, boto3
    Successfully installed boto3-1.44.18 botocore-1.44.18 jmespath-1.1.0 s3transfer-0.19.3
    Note: you may need to restart the kernel to use updated packages.


Comprobacion de la conexion a AWS de s3


```python
import os
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import boto3
import pandas as pd
import requests

try:
    s3 = boto3.client(
                    's3',
                    aws_access_key_id="...",
                    aws_secret_access_key="...",
                    aws_session_token="...",
                    region_name="us-east-1")
    buckets = s3.list_buckets()
    print(buckets)
except Exception as e:
    print("Error")
    print(e)
```

    {'ResponseMetadata': {'RequestId': '81QFRMCE4Y5WG1CM', 'HostId': 'Lig0X/6dCiYAvlgh8qhdNfymbkBwyN4pJu6eNPO0FO3Tbd5ZtYhQRzpy46B+q/uGL5KpeIBpwgY=', 'HTTPStatusCode': 200, 'HTTPHeaders': {'x-amz-id-2': 'Lig0X/6dCiYAvlgh8qhdNfymbkBwyN4pJu6eNPO0FO3Tbd5ZtYhQRzpy46B+q/uGL5KpeIBpwgY=', 'x-amz-request-id': '81QFRMCE4Y5WG1CM', 'server': 'AmazonS3', 'date': 'Sun, 06 Dec 2026 10:49:53 GMT', 'content-type': 'application/xml', 'transfer-encoding': 'chunked'}, 'RetryAttempts': 0}, 'Buckets': [{'Name': 'datalake-turismo-bronce-smm', 'CreationDate': datetime.datetime(2026, 12, 3, 16, 6, 13, tzinfo=tzlocal()), 'BucketArn': 'arn:aws:s3:::datalake-turismo-bronce-smm'}, {'Name': 'sergio-pruebas-bda-san-andres-2026', 'CreationDate': datetime.datetime(2026, 11, 10, 9, 9, 18, tzinfo=tzlocal()), 'BucketArn': 'arn:aws:s3:::sergio-pruebas-bda-san-andres-2026'}], 'Owner': {'ID': '9ef468fcb121872adab418ac2dd95f6c91d15dea718c6c955bc72de8fa0ee844'}}

Creacion de bucket

```python
def crear_bucket():
    s3.create_bucket(Bucket="datalake-turismo-bronce-smm")
```


```python
crear_bucket()
```

Carga de archivos


```python
from pathlib import Path

DIR = Path("/home/jovyan/work/bronce")
RUTA_MITECO = DIR / "playas.csv"
RUTA_AEMET = DIR / "Playas_codigos.csv"

print(os.listdir(DIR))
print(RUTA_MITECO.exists(), RUTA_AEMET.exists())   # deben salir True True
```

    ['.ipynb_checkpoints', 'playas.csv', 'Playas_codigos.csv', 'Untitled.ipynb']
    True True



```python
def carga_archivos():
    s3.upload_file(RUTA_AEMET, 'datalake-turismo-bronce-smm', 'bronce/catalogos/aemet_codigos/v1/playas_codigos.csv')
    s3.upload_file(RUTA_MITECO, 'datalake-turismo-bronce-smm', 'bronce/catalogos/miteco_playas/v1/playas.csv')
```


```python
carga_archivos()
```

Lectura de los csv


```python
# MITECO: coma, UTF-8
df_miteco = pd.read_csv(RUTA_MITECO, sep=",", encoding="utf-8",
                        dtype={"Código_IN": str})
df_miteco["Código_IN"] = df_miteco["Código_IN"].str.zfill(5)

# AEMET: punto y coma, latin1
df_aemet = pd.read_csv(RUTA_AEMET, sep=";", encoding="latin1",
                       dtype={"ID_PLAYA": str, "ID_MUNICIPIO": str})
df_aemet["ID_PLAYA"] = df_aemet["ID_PLAYA"].str.zfill(7)
df_aemet["ID_MUNICIPIO"] = df_aemet["ID_MUNICIPIO"].str.zfill(5)

print("MITECO:", df_miteco.shape)
print("AEMET: ", df_aemet.shape)
print(df_miteco.columns.tolist())
print(df_aemet.columns.tolist())
display(df_miteco[["Identifica", "Nombre", "Provincia", "Término_M", "Código_IN"]].head())
display(df_aemet.head())
```

    MITECO: (3554, 80)
    AEMET:  (591, 8)
    ['X', 'Y', 'OBJECTID', 'Comunidad_', 'Provincia', 'Isla', 'Código_IN', 'Término_M', 'Web_munici', 'Identifica', 'Nombre', 'Nombre_alt', 'Nombre_a_1', 'Descripci', 'Longitud', 'Anchura', 'Variación', 'Grado_ocup', 'Grado_urba', 'Paseo_mar', 'Tipo_paseo', 'Tipo_de_ar', 'Condicione', 'Zona_fonde', 'Nudismo', 'Vegetació', 'Vegetaci_1', 'Actuacione', 'Actuacio_1', 'Bandera_az', 'Auxilio_y_', 'Auxilio_y1', 'Señalizac', 'Señaliza_', 'Forma_de_a', 'Señaliza1', 'Acceso_dis', 'Carretera_', 'Autobús', 'Autobús_t', 'Aparcamien', 'Aparcami_1', 'Aparcami_2', 'Aseos', 'Lavapies', 'Duchas', 'Teléfonos', 'Papelera', 'Servicio_l', 'Alquiler_s', 'Alquiler_h', 'Alquiler_n', 'Oficina_tu', 'Establecim', 'Establec_1', 'Zona_infan', 'Zona_depor', 'Club_naút', 'Submarinis', 'Zona_Surf', 'Observacio', 'Coordenada', 'Coordena_1', 'Huso', 'Coordena_2', 'Coordena_3', 'Puerto_dep', 'Web_puerto', 'Distancia_', 'Hospital', 'Dirección', 'Teléfono_', 'Distancia1', 'Composici', 'Fachada_Li', 'Espacio_pr', 'Espacio__1', 'Coordena_4', 'Coordena_5', 'URL_MAGRAM']
    ['ID_PLAYA', 'NOMBRE_PLAYA', 'ID_PROVINCIA', 'NOMBRE_PROVINCIA', 'ID_MUNICIPIO', 'NOMBRE_MUNICIPIO', 'LATITUD', 'LONGITUD']



<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Identifica</th>
      <th>Nombre</th>
      <th>Provincia</th>
      <th>Término_M</th>
      <th>Código_IN</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>316.0</td>
      <td>La Venus</td>
      <td>Málaga</td>
      <td>Marbella</td>
      <td>29069</td>
    </tr>
    <tr>
      <th>1</th>
      <td>318.0</td>
      <td>Las Cañas</td>
      <td>Málaga</td>
      <td>Marbella</td>
      <td>29069</td>
    </tr>
    <tr>
      <th>2</th>
      <td>330.0</td>
      <td>Calahonda</td>
      <td>Málaga</td>
      <td>Mijas</td>
      <td>29070</td>
    </tr>
    <tr>
      <th>3</th>
      <td>402904.0</td>
      <td>El Charcón</td>
      <td>Málaga</td>
      <td>Mijas</td>
      <td>29070</td>
    </tr>
    <tr>
      <th>4</th>
      <td>450301.0</td>
      <td>L'Espigó</td>
      <td>Alicante/Alacant</td>
      <td>Altea</td>
      <td>03018</td>
    </tr>
  </tbody>
</table>
</div>



<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>ID_PLAYA</th>
      <th>NOMBRE_PLAYA</th>
      <th>ID_PROVINCIA</th>
      <th>NOMBRE_PROVINCIA</th>
      <th>ID_MUNICIPIO</th>
      <th>NOMBRE_MUNICIPIO</th>
      <th>LATITUD</th>
      <th>LONGITUD</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>0301101</td>
      <td>Raco de l'Albir</td>
      <td>3</td>
      <td>Alacant/Alicante</td>
      <td>03011</td>
      <td>l'Alfàs del Pi</td>
      <td>38º 34' 31"</td>
      <td>-00º 03' 52"</td>
    </tr>
    <tr>
      <th>1</th>
      <td>0301401</td>
      <td>Sant Joan / San Juan</td>
      <td>3</td>
      <td>Alacant/Alicante</td>
      <td>03014</td>
      <td>Alicante/Alacant</td>
      <td>38º 22' 48"</td>
      <td>-00º 24' 32"</td>
    </tr>
    <tr>
      <th>2</th>
      <td>0301408</td>
      <td>El Postiguet</td>
      <td>3</td>
      <td>Alacant/Alicante</td>
      <td>03014</td>
      <td>Alicante/Alacant</td>
      <td>38º 20' 46"</td>
      <td>-00º 28' 38"</td>
    </tr>
    <tr>
      <th>3</th>
      <td>0301410</td>
      <td>Saladar</td>
      <td>3</td>
      <td>Alacant/Alicante</td>
      <td>03014</td>
      <td>Alicante/Alacant</td>
      <td>38º 17' 02"</td>
      <td>-00º 31' 08"</td>
    </tr>
    <tr>
      <th>4</th>
      <td>0301808</td>
      <td>La Roda</td>
      <td>3</td>
      <td>Alacant/Alicante</td>
      <td>03018</td>
      <td>Altea</td>
      <td>38º 36' 29"</td>
      <td>-00º 02' 16"</td>
    </tr>
  </tbody>
</table>
</div>


Comprobamos como aparecen las provinvias en MITECO


```python
print(df_miteco["Provincia"].value_counts().head(10))
```

    Provincia
    A Coruña                  414
    Pontevedra                374
    Illes Balears             348
    Las Palmas                322
    Santa Cruz de Tenerife    239
    Asturias                  208
    Murcia                    200
    Girona                    187
    Alicante/Alacant          179
    Málaga                    135
    Name: count, dtype: int64


Elejimos la provincia y elejimos la 15 primeras playas que nos salen


```python
PROVINCIA = "Málaga"   # cámbiala por la tuya, exactamente como salga arriba

ine_codes = (
    df_miteco.loc[df_miteco["Provincia"] == PROVINCIA, "Código_IN"]
    .dropna()
    .unique()
)
print(len(ine_codes), "municipios costeros")

playas_sel = df_aemet[df_aemet["ID_MUNICIPIO"].isin(ine_codes)].head(15)
print(len(playas_sel), "playas AEMET seleccionadas")
display(playas_sel[["ID_PLAYA", "NOMBRE_PLAYA", "NOMBRE_MUNICIPIO"]])
```

    14 municipios costeros
    15 playas AEMET seleccionadas



<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>ID_PLAYA</th>
      <th>NOMBRE_PLAYA</th>
      <th>NOMBRE_MUNICIPIO</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>315</th>
      <td>2902503</td>
      <td>Bil-Bil y Arroyo de la Miel</td>
      <td>Benalmádena</td>
    </tr>
    <tr>
      <th>316</th>
      <td>2902514</td>
      <td>Carvajal</td>
      <td>Benalmádena</td>
    </tr>
    <tr>
      <th>317</th>
      <td>2904101</td>
      <td>Ancha</td>
      <td>Casares</td>
    </tr>
    <tr>
      <th>318</th>
      <td>2905106</td>
      <td>La Rada</td>
      <td>Estepona</td>
    </tr>
    <tr>
      <th>319</th>
      <td>2905402</td>
      <td>Los Boliches - Las Gaviotas</td>
      <td>Fuengirola</td>
    </tr>
    <tr>
      <th>320</th>
      <td>2906707</td>
      <td>La Malagueta</td>
      <td>Málaga</td>
    </tr>
    <tr>
      <th>321</th>
      <td>2906712</td>
      <td>El Dedo - El Chanquete</td>
      <td>Málaga</td>
    </tr>
    <tr>
      <th>322</th>
      <td>2906801</td>
      <td>Sabinillas</td>
      <td>Manilva</td>
    </tr>
    <tr>
      <th>323</th>
      <td>2906906</td>
      <td>Rio Verde - Puerto Banús</td>
      <td>Marbella</td>
    </tr>
    <tr>
      <th>324</th>
      <td>2906912</td>
      <td>La Bajadilla</td>
      <td>Marbella</td>
    </tr>
    <tr>
      <th>325</th>
      <td>2906921</td>
      <td>Alicate - Costa Bella - Pinomar</td>
      <td>Marbella</td>
    </tr>
    <tr>
      <th>326</th>
      <td>2907002</td>
      <td>La Butibamba</td>
      <td>Mijas</td>
    </tr>
    <tr>
      <th>327</th>
      <td>2907502</td>
      <td>Torrecilla</td>
      <td>Nerja</td>
    </tr>
    <tr>
      <th>328</th>
      <td>2907509</td>
      <td>Burriana</td>
      <td>Nerja</td>
    </tr>
    <tr>
      <th>329</th>
      <td>2908202</td>
      <td>Rincón de la Victoria</td>
      <td>Rincón de la Victoria</td>
    </tr>
  </tbody>
</table>
</div>



```python
ids_playa = playas_sel["ID_PLAYA"].tolist()
print(ids_playa)
print(all(len(i) == 7 for i in ids_playa))   # debe dar True
```

    ['2902503', '2902514', '2904101', '2905106', '2905402', '2906707', '2906712', '2906801', '2906906', '2906912', '2906921', '2907002', '2907502', '2907509', '2908202']
    True


Probar la API de AEMET

Añadimos la API key


```python
AEMET_API_KEY = "..."
```

Hacemos la prueba con una playa para comprobar que funcione correctamente


```python
id_playa = ids_playa[0]
url_endpoint = f"https://opendata.aemet.es/opendata/api/prediccion/especifica/playa/{id_playa}"
headers = {"api_key": AEMET_API_KEY, "Accept": "application/json"}

# PASO 1: petición de control
resp_control = requests.get(url_endpoint, headers=headers, timeout=10)
print("HTTP:", resp_control.status_code)
info_control = resp_control.json()
print(info_control)
```

    HTTP: 200
    {'descripcion': 'exito', 'estado': 200, 'datos': 'https://opendata.aemet.es/opendata/sh/c0c9490b', 'metadatos': 'https://opendata.aemet.es/opendata/sh/8ca2e7e3'}



```python
if info_control.get("estado") == 200:
    resp_datos = requests.get(info_control["datos"], timeout=10)
    resp_datos.raise_for_status()

    # AEMET sirve este JSON en ISO-8859-15, hay que forzarlo para conservar tildes y eñes
    resp_datos.encoding = "ISO-8859-15"
    datos_prediccion = resp_datos.json()

    print(type(datos_prediccion))
    print(json.dumps(datos_prediccion, ensure_ascii=False, indent=2)[:1500])
else:
    print("Sin datos:", info_control.get("descripcion"))
```

    <class 'list'>
    [
      {
        "origen": {
          "productor": "Agencia Estatal de Meteorología - AEMET. Gobierno de España",
          "web": "http://www.aemet.es",
          "language": "es",
          "copyright": "© AEMET. Autorizado el uso de la información y su reproducción citando a AEMET como autora de la misma.",
          "notaLegal": "http://www.aemet.es/es/nota_legal"
        },
        "elaborado": "2026-12-06T08:51:21",
        "nombre": "Bil-Bil y Arroyo de la Miel",
        "localidad": 29025,
        "prediccion": {
          "dia": [
            {
              "estadoCielo": {
                "value": "",
                "f1": 100,
                "descripcion1": "despejado",
                "f2": 100,
                "descripcion2": "despejado"
              },
              "viento": {
                "value": "",
                "f1": 210,
                "descripcion1": "flojo",
                "f2": 220,
                "descripcion2": "moderado"
              },
              "oleaje": {
                "value": "",
                "f1": 310,
                "descripcion1": "débil",
                "f2": 310,
                "descripcion2": "débil"
              },
              "tMaxima": {
                "value": "",
                "valor1": 19
              },
              "sTermica": {
                "value": "",
                "valor1": 440,
                "descripcion1": "fresco"
              },
              "tAgua": {
                "value": "",
                "valor1": 18
              },
              "uvMax": {
                "value": "",
                "valor1": 2
              },
              "fecha": 20261206,
              "tmaxima": {
              


Ahora que hemos visto que respondio bien con una playa pasamos a hacerlos con las 15 playas


```python
def obtener_prediccion(id_playa):
    url = f"https://opendata.aemet.es/opendata/api/prediccion/especifica/playa/{id_playa}"
    headers = {"api_key": AEMET_API_KEY, "Accept": "application/json"}
    try:
        r1 = requests.get(url, headers=headers, timeout=10)
        if r1.status_code == 429:
            print(f"WARNING {id_playa}: límite de peticiones (429)")
            return None
        r1.raise_for_status()
        control = r1.json()

        if control.get("estado") != 200:
            print(f"WARNING {id_playa}: sin datos ({control.get('descripcion')})")
            return None

        r2 = requests.get(control["datos"], timeout=10)
        r2.raise_for_status()
        r2.encoding = "ISO-8859-15"
        return r2.json()
    except requests.exceptions.RequestException as e:
        print(f"WARNING {id_playa}: error de red/HTTP -> {e}")
        return None
```

Ahora hacemos el bucle principal


```python
BUCKET = "datalake-turismo-bronce-smm"
```


```python
subidos = 0
fallidos = []

for id_playa in ids_playa:
    datos = obtener_prediccion(id_playa)

    if datos is None:
        fallidos.append(id_playa)
    else:
        ahora = datetime.now(timezone.utc)
        ts = ahora.strftime("%Y-%m-%dT%H:%M:%SZ")
        particion = f"year={ahora.year}/month={ahora.month:02d}/day={ahora.day:02d}"
        key = (f"bronce/meteorologia/aemet_prediccion_playas/{particion}/"
               f"pred_playa_{id_playa}_{ahora.strftime('%H%M%S')}.json")

        s3.put_object(
            Bucket=BUCKET,
            Key=key,
            Body=json.dumps(datos, ensure_ascii=False, indent=2).encode("utf-8"),
            ContentType="application/json",
            Metadata={"source": "AEMET_API", "ingestion_timestamp": ts},
        )
        subidos += 1
        print(f"OK {id_playa} -> {key}")

    time.sleep(1.5)   # evita el HTTP 429

print(f"\nResumen: {subidos} subidos, {len(fallidos)} fallidos {fallidos}")
```

    OK 2902503 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2902503_105611.json
    OK 2902514 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2902514_105613.json
    OK 2904101 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2904101_105615.json
    OK 2905106 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2905106_105617.json
    OK 2905402 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2905402_105619.json
    OK 2906707 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906707_105621.json
    OK 2906712 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906712_105622.json
    OK 2906801 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906801_105624.json
    OK 2906906 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906906_105626.json
    OK 2906912 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906912_105628.json
    OK 2906921 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906921_105630.json
    OK 2907002 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2907002_105632.json
    OK 2907502 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2907502_105634.json
    OK 2907509 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2907509_105636.json
    OK 2908202 -> bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2908202_105638.json
    
    Resumen: 15 subidos, 0 fallidos []


 Ahora comprobamos que todo haya funcionado correctamente comprobando el contenido del bucket


```python
resp = s3.list_objects_v2(Bucket=BUCKET, Prefix="bronce/")
for obj in resp.get("Contents", []):
    print(obj["Key"], obj["Size"], "bytes")
```

    bronce/catalogos/aemet_codigos/v1/playas_codigos.csv 45445 bytes
    bronce/catalogos/miteco_playas/v1/playas.csv 3479191 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2902503_105611.json 4376 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2902514_105613.json 4353 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2904101_105615.json 4344 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2905106_105617.json 4350 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2905402_105619.json 4372 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906707_105621.json 4355 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906712_105622.json 4357 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906801_105624.json 4373 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906906_105626.json 4368 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906912_105628.json 4347 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2906921_105630.json 4374 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2907002_105632.json 4353 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2907502_105634.json 4350 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2907509_105636.json 4349 bytes
    bronce/meteorologia/aemet_prediccion_playas/year=2026/month=12/day=06/pred_playa_2908202_105638.json 4363 bytes

## Código fuente

Proyecto completo (scripts, notebook y datos): [pr0301_ingesta_bronce.zip](pr0301_ingesta_bronce.zip)