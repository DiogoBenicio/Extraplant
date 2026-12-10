import os
import json
import requests
import pandas as pd
from datetime import datetime
from aquacrop import AquaCropModel, Soil, Crop, InitialWaterContent


def carregar_regioes():
    """Carrega o catálogo de regiões da fonte única (regions.json, ao lado deste arquivo)."""
    caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'regions.json')
    with open(caminho, encoding='utf-8') as f:
        registros = json.load(f)
    return {
        r['id']: {'nome': r['nome'], 'lat': r['lat'], 'lon': r['lon'], 'solo': r['solo']}
        for r in registros
    }


# Configurações de regiões (fonte única: regions.json)
REGIOES = carregar_regioes()

CULTURAS_VALIDAS = ['Maize', 'Wheat', 'Rice', 'Cotton', 'Potato', 'Tomato', 'Soybean']
AGUA_NOMINAL = ('FC', 'WP', 'SAT')
AGUA_FORMATO = '"FC", "WP", "SAT" ou percentual de 0 a 100'


class DadosClimaticosIncompletos(Exception):
    """Valor de preenchimento -999 da NASA POWER em algum parâmetro."""

    def __init__(self, datas):
        super().__init__('Dados climáticos incompletos')
        self.datas = datas


def interpretar_agua(agua):
    """Devolve ('nominal', 'FC') ou ('pct', float); None se inválido."""
    if isinstance(agua, bool):
        return None
    if isinstance(agua, str) and agua in AGUA_NOMINAL:
        return ('nominal', agua)
    if isinstance(agua, (int, float, str)):
        try:
            valor = float(agua)
        except ValueError:
            return None
        if valor == valor and 0 <= valor <= 100:
            return ('pct', valor)
    return None


def _erro(status, corpo):
    return {
        'statusCode': status,
        'headers': {'Content-Type': 'application/json'},
        'body': json.dumps(corpo)
    }


def buscar_dados_nasa_power(latitude, longitude, data_inicio, data_fim):
    """
    Busca dados climáticos da NASA POWER API.
    
    TODO: FUTURO - DynamoDB Cache
    1. Verificar se dados existem no DynamoDB (PK: lat_lon, SK: period)
    2. Se existir, retornar do cache
    3. Se não existir, buscar da NASA e salvar no DynamoDB
    """
    parametros = ['T2M_MAX', 'T2M_MIN', 'PRECTOTCORR', 'ALLSKY_SFC_SW_DWN']
    
    base_url = "https://power.larc.nasa.gov/api/temporal/daily/point"
    params = {
        'parameters': ','.join(parametros),
        'community': 'AG',
        'longitude': longitude,
        'latitude': latitude,
        'start': data_inicio.replace('-', ''),
        'end': data_fim.replace('-', ''),
        'format': 'JSON'
    }
    
    response = requests.get(base_url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()
    
    parametros_data = data['properties']['parameter']
    
    temp_max = list(parametros_data['T2M_MAX'].values())
    temp_min = list(parametros_data['T2M_MIN'].values())
    precip = list(parametros_data['PRECTOTCORR'].values())
    rad = list(parametros_data['ALLSKY_SFC_SW_DWN'].values())
    
    datas_ausentes = [
        f"{d[:4]}-{d[4:6]}-{d[6:]}"
        for d in parametros_data['T2M_MAX'].keys()
        if any(parametros_data[p].get(d) == -999 for p in parametros)
    ]
    if datas_ausentes:
        raise DadosClimaticosIncompletos(datas_ausentes)
    
    et0 = [0.0023 * ((tmax + tmin)/2 + 17.8) * ((tmax - tmin)**0.5) * (r * 0.408) 
           for tmax, tmin, r in zip(temp_max, temp_min, rad)]
    
    df = pd.DataFrame({
        'MinTemp': temp_min,
        'MaxTemp': temp_max,
        'Precipitation': precip,
        'ReferenceET': et0,
        'Date': pd.to_datetime(list(parametros_data['T2M_MAX'].keys()), format='%Y%m%d')
    })
    
    # TODO: Salvar no DynamoDB após buscar da NASA
    
    return df


def simular_crescimento(regiao, dt_i, dt_f, daily=True, agua="FC", crop="Maize"):
    """Simula o crescimento de uma cultura usando AquaCrop."""
    if regiao not in REGIOES:
        raise ValueError(f"Região {regiao} não existe. Regiões válidas: {list(REGIOES.keys())}")
    
    reg = REGIOES[regiao]
    weather = buscar_dados_nasa_power(reg['lat'], reg['lon'], dt_i, dt_f)
    
    tipo_agua = interpretar_agua(agua)
    if tipo_agua is None:
        raise ValueError(f"Valor de agua inválido. Use {AGUA_FORMATO}")
    if tipo_agua[0] == 'pct':
        umidade = InitialWaterContent(wc_type='Pct', value=[tipo_agua[1]])
    else:
        umidade = InitialWaterContent(value=[tipo_agua[1]])
    
    modelo = AquaCropModel(
        sim_start_time=dt_i.replace('-', '/'),
        sim_end_time=dt_f.replace('-', '/'),
        weather_df=weather,
        soil=Soil(soil_type=reg['solo']),
        crop=Crop(crop, planting_date=dt_i.split('-')[1] + '/' + dt_i.split('-')[2]),
        initial_water_content=umidade
    )
    
    modelo.run_model(till_termination=True)
    cg = modelo._outputs.crop_growth
    wf = modelo._outputs.water_flux
    fs = modelo._outputs.final_stats
    
    positivos = cg[cg['biomass'] > 0]
    fim = positivos.index.max() if len(positivos) > 0 else None
    
    if fim is None:
        res = pd.DataFrame({'alt_cm': [], 'bio_ton': []})
    elif daily:
        res = pd.DataFrame({
            'alt_cm': (cg['z_root'] * 100).round(1),
            'bio_ton': (cg['biomass'] / 1000).round(2)
        }).iloc[:fim + 1]
    else:
        cg['week'] = (cg.index // 7) + 1
        w = cg.groupby('week').agg({'z_root': 'last', 'biomass': 'last'}).reset_index()
        res = pd.DataFrame({
            'alt_cm': (w['z_root'] * 100).round(1),
            'bio_ton': (w['biomass'] / 1000).round(2)
        })
        res = res[res.index < (fim // 7) + 1]
    
    tr_sum = wf['Tr'].sum()
    
    prod_final = fs.iloc[0, 4] if len(fs) > 0 else 0
    
    solo = {
        'regiao': reg['nome'],
        'infilt': round(wf['Infl'].sum(), 1),
        'escoa': round(wf['Runoff'].sum(), 1),
        'percol': round(wf['DeepPerc'].sum(), 1),
        'stress': round(wf['TrPot'].sum() - tr_sum, 1),
        'efic': round((prod_final / tr_sum * 100), 2) if (tr_sum > 0 and len(fs) > 0) else 0,
        'prod': round(prod_final, 2) if len(fs) > 0 else 0
    }
    
    # Converter DataFrame para lista de dicts para JSON
    crescimento_list = res.to_dict('records')
    
    return crescimento_list, solo


def lambda_handler(event, context):
    """
    Handler principal da Lambda Function.
    
    Espera um POST com JSON,p.ex.:
    {
        "regiao": 60,
        "dt_i": "2024-10-15",
        "dt_f": "2025-10-03",
        "daily": false,
        "agua": "FC",
        "crop": "Maize"
    }
    """
    try:
        # Parse do body (pode vir como string ou dict)
        if isinstance(event.get('body'), str):
            body = json.loads(event['body'])
        else:
            body = event.get('body', event)
        
        # Extrair parâmetros com valores padrão
        regiao = body.get('regiao')
        dt_i = body.get('dt_i')
        dt_f = body.get('dt_f')
        daily = body.get('daily', True)
        agua = body.get('agua', 'FC')
        crop = body.get('crop', 'Maize')
        
        # Validações básicas
        if regiao is None:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({
                    'error': 'Parâmetro "regiao" é obrigatório',
                    'regioes_validas': list(REGIOES.keys())
                })
            }
        
        if not dt_i or not dt_f:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({
                    'error': 'Parâmetros "dt_i" e "dt_f" são obrigatórios',
                    'formato': 'YYYY-MM-DD'
                })
            }
        
        if not isinstance(dt_i, str) or not isinstance(dt_f, str):
            return _erro(400, {
                'error': 'Parâmetros "dt_i" e "dt_f" devem ser texto',
                'formato': 'YYYY-MM-DD'
            })
        
        # Validar formato de data
        try:
            data_i = datetime.strptime(dt_i, '%Y-%m-%d')
            data_f = datetime.strptime(dt_f, '%Y-%m-%d')
        except ValueError:
            return _erro(400, {'error': 'Formato de data inválido. Use YYYY-MM-DD'})
        
        if data_f <= data_i:
            return _erro(400, {'error': '"dt_f" deve ser posterior a "dt_i"'})
        
        if not isinstance(daily, bool):
            return _erro(400, {'error': '"daily" deve ser booleano (true ou false)'})
        
        if not isinstance(crop, str) or crop not in CULTURAS_VALIDAS:
            return _erro(400, {
                'error': 'Cultura não suportada',
                'culturas_validas': CULTURAS_VALIDAS
            })
        
        if interpretar_agua(agua) is None:
            return _erro(400, {
                'error': 'Valor de "agua" inválido',
                'formato': AGUA_FORMATO
            })
        
        # Executar simulação
        crescimento, solo = simular_crescimento(
            regiao=int(regiao),
            dt_i=dt_i,
            dt_f=dt_f,
            daily=daily,
            agua=agua,
            crop=crop
        )
        
        # Retornar resultado
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json'
               # 'Access-Control-Allow-Origin': '*'  # CORS configurado no function-url-config
            },
            'body': json.dumps({
                'crescimento': crescimento,
                'solo': solo
            }, ensure_ascii=False)
        }
        
    except ValueError as e:
        return {
            'statusCode': 400,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'error': str(e)
            })
        }
    
    except DadosClimaticosIncompletos as e:
        return _erro(502, {
            'error': 'Dados climáticos incompletos',
            'details': e.datas
        })
    
    except requests.exceptions.RequestException as e:
        return {
            'statusCode': 502,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'error': 'Erro ao buscar dados da NASA API',
                'details': str(e)
            })
        }
    
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'error': 'Erro interno do servidor',
                'details': str(e)
            })
        }
