"""Confere os números do README usando o SQL do próprio notebook (não uma cópia dele).

Rodar na raiz: python -m pytest -q      (baixa os dados na primeira vez)"""
import json
import urllib.request
from pathlib import Path
import duckdb, numpy as np, pytest

RAIZ = Path(__file__).parents[1]
BASE = 'https://raw.githubusercontent.com/olist/work-at-olist-data/master/datasets/olist_{}_dataset.csv'


@pytest.fixture(scope='module')
def con():
    dados = RAIZ / 'data'; dados.mkdir(exist_ok=True)
    c = duckdb.connect()
    for t in ['orders', 'order_items', 'order_reviews', 'customers', 'sellers']:
        arq = dados / f'{t}.csv'
        if not arq.exists(): urllib.request.urlretrieve(BASE.format(t), arq)
        c.execute(f"CREATE TABLE {t} AS SELECT * FROM read_csv('{arq}', header=true, quote='\"', escape='\"')")
    celulas = json.loads((RAIZ / 'delivery_delay.ipynb').read_text(encoding='utf-8'))['cells']
    codigo = next(s for s in (''.join(x['source']) for x in celulas) if 'CREATE TABLE base' in s)
    c.execute(codigo.split("'''")[1])
    return c


def um(con, sql): return con.execute(sql).fetchone()


def test_quantos_pedidos_e_quantos_atrasam(con):
    assert um(con, 'SELECT COUNT(*), COUNT(*) FILTER (atraso > 0) FROM base') == (96469, 6533)


def test_a_nota_cai_de_4_29_para_2_27(con):
    assert con.execute('SELECT ROUND(AVG(nota), 2) FROM base GROUP BY atraso > 0 ORDER BY atraso > 0').fetchall() == [(4.29,), (2.27,)]


def test_72_por_cento_postados_no_prazo_e_12_dos_dias_do_vendedor(con):
    prazo, dias = um(con, '''SELECT 100.0*AVG((NOT postou_tarde)::INT), 100.0*SUM(LEAST(atraso, postagem_tarde_dias))/SUM(atraso)
                             FROM base WHERE atraso > 0''')
    assert (round(prazo), round(dias)) == (72, 12)


def test_sp_rj_atrasa_tres_vezes_sp_sp(con):
    taxa = dict(con.execute("SELECT para, 100.0*AVG((atraso > 0)::INT) FROM base WHERE de = 'SP' AND para IN ('SP', 'RJ') GROUP BY 1").fetchall())
    assert round(taxa['RJ'], 1) == 14.1 and round(taxa['RJ'] / taxa['SP']) == 3


def test_regua_por_rota_aprendida_em_2017_e_testada_em_2018(con):
    b = con.sql('SELECT * FROM base').df(); b['rota'] = b.de + ' → ' + b.para
    treino, teste = b[b.compra.dt.year == 2017], b[b.compra.dt.year == 2018]
    g = treino.groupby('rota').entregue.agg(n='size', p95=lambda x: x.quantile(.95))
    p = np.ceil(teste.rota.map(g[g.n >= 100].p95).fillna(teste.para.map(treino.groupby('para').entregue.quantile(.95))))
    rj = teste.rota == 'SP → RJ'
    assert round(100 * (teste.entregue > teste.prometido).mean(), 1) == 7.7
    assert round(100 * (teste.entregue > p).mean(), 1) == 5.3
    assert round(100 * (teste.entregue > p)[rj].mean(), 1) == 7.5
