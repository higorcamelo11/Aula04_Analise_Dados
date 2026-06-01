from sqlalchemy import create_engine
import pandas as pd


host = 'localhost'
user = 'root'
password = ''
database = 'bd_mod02_aula03'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)


que1 = '''
    SELECT * 
    FROM materiais_construcao;
'''

que2 = '''
    SELECT produto, preco 
    FROM materiais_construcao;
'''

que3 = '''
    SELECT * 
    FROM materiais_construcao
    WHERE categoria = 'cimento';
'''

que4 = '''
    SELECT * 
    FROM materiais_construcao
    WHERE preco > 200;
'''

que5 = '''
    SELECT * 
    FROM materiais_construcao
    WHERE categoria = 'agregado'
    AND preco > 200;
'''

que6 = '''
    SELECT * 
    FROM materiais_construcao
    WHERE categoria = 'cimento'
    AND quantidade_vendida > 3000;
'''

que7 = '''
    SELECT * 
    FROM materiais_construcao
    WHERE fornecedor = 'local'
    OR fornecedor = 'VOTORAN';
'''

que8 = '''
    SELECT *
    FROM materiais_construcao
    WHERE categoria = 'alvenaria'
    AND fornecedor = 'olaria'
'''

df_prod = pd.read_sql(que1, engine)
df_prod_preco = pd.read_sql(que2, engine)
df_prod_cimento = pd.read_sql(que3, engine)
df_prod_200 = pd.read_sql(que4, engine)
df_prod_agre_200 = pd.read_sql(que5, engine)
df_prod_cimento_3000 = pd.read_sql(que6, engine)
df_prod_local_votoran = pd.read_sql(que7, engine)
df_prod_alve_olaria = pd.read_sql(que8, engine)

print(df_prod)
