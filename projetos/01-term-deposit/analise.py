import pandas as pd
import numpy as np
df = pd.read_csv('Bank Target Marketing Dataset.csv')

# 1. Tratamento Inicial: Criando coluna binaria de conversao
df['target'] = df['deposit'].map({'yes': 1, 'no': 0})

# Taxa geral de conversao do banco
taxa_geral = df['target'].mean() * 100
print(f"--- Taxa Geral de Conversão da Campanha: {taxa_geral:.2f}% ---\n")

# DIMENSÃO 1: PERFIL DEMOGRÁFICO E SOCIAL
print("=== 1. CONVERSÃO POR OCUPAÇÃO (JOB) ===")
job_conv = df.groupby('job')['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
job_conv['Taxa_Conversao'] = job_conv['Taxa_Conversao'] * 100
print(job_conv.sort_values(by='Taxa_Conversao', ascending=False))

print("\n=== 2. CONVERSÃO POR ESTADO CIVIL (MARITAL) ===")
marital_conv = df.groupby('marital')['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
marital_conv['Taxa_Conversao'] = marital_conv['Taxa_Conversao'] * 100
print(marital_conv.sort_values(by='Taxa_Conversao', ascending=False))

print("\n=== 3. CONVERSÃO POR ESCOLARIDADE (EDUCATION) ===")
edu_conv = df.groupby('education')['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
edu_conv['Taxa_Conversao'] = edu_conv['Taxa_Conversao'] * 100
print(edu_conv.sort_values(by='Taxa_Conversao', ascending=False))

# Faixas etárias para entender o efeito da idade (age)
df['faixa_etaria'] = pd.cut(df['age'], bins=[0, 25, 35, 50, 60, 100], labels=['<25', '25-35', '36-50', '51-60', '>60'])
print("\n=== 4. CONVERSÃO POR FAIXA ETÁRIA (AGE) ===")
age_conv = df.groupby('faixa_etaria', observed=False)['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
age_conv['Taxa_Conversao'] = age_conv['Taxa_Conversao'] * 100
print(age_conv.sort_values(by='Taxa_Conversao', ascending=False))

# DIMENSÃO 2: SAÚDE FINANCEIRA E COMPROMETIMENTO

print("\n=== 5. IMPACTO DE INADIMPLÊNCIA (DEFAULT) ===")
default_conv = df.groupby('default')['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
default_conv['Taxa_Conversao'] = default_conv['Taxa_Conversao'] * 100
print(default_conv)

print("\n=== 6. IMPACTO DE FINANCIAMENTO IMOBILIÁRIO (HOUSING) ===")
housing_conv = df.groupby('housing')['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
housing_conv['Taxa_Conversao'] = housing_conv['Taxa_Conversao'] * 100
print(housing_conv)    

print("\n=== 7. IMPACTO DE EMPRÉSTIMO PESSOAL (LOAN) ===")
loan_conv = df.groupby('loan')['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
loan_conv['Taxa_Conversao'] = loan_conv['Taxa_Conversao'] * 100
print(loan_conv)

print("\n=== 8. MÉDIA E MEDIANA DE SALDO (BALANCE) POR ACEITAÇÃO ===")
balance_stats = df.groupby('deposit')['balance'].agg(['mean', 'median', 'count'])
print(balance_stats)

# Dividindo o saldo em 4 faixas (quartis)
df['faixa_saldo'] = pd.qcut(df['balance'], q=4, labels=['Baixo', 'Médio-Baixo', 'Médio-Alto', 'Alto'])
print("\n=== 9. CONVERSÃO POR FAIXA DE SALDO (BALANCE QUARTILES) ===")
balance_conv = df.groupby('faixa_saldo', observed=False)['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
balance_conv['Taxa_Conversao'] = balance_conv['Taxa_Conversao'] * 100
print(balance_conv)


# DIMENSÃO 3: DINÂMICA E ESFORÇO DA CAMPANHA

print("\n=== 10. CONVERSÃO POR TIPO DE CONTATO (CONTACT) ===")
contact_conv = df.groupby('contact')['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
contact_conv['Taxa_Conversao'] = contact_conv['Taxa_Conversao'] * 100
print(contact_conv.sort_values(by='Taxa_Conversao', ascending=False))

print("\n=== 11. CONVERSÃO POR MÊS DO CONTATO (MONTH) ===")
# Ordenando cronologicamente os meses
ordem_meses = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
month_conv = df.groupby('month')['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
month_conv['Taxa_Conversao'] = month_conv['Taxa_Conversao'] * 100
print(month_conv.reindex(ordem_meses).dropna().sort_values(by='Taxa_Conversao', ascending=False))

print("\n=== 12. IMPACTO DO NÚMERO DE LIGAÇÕES NESTA CAMPANHA (CAMPAIGN) ===")
# Faixas de contatos efetuados na campanha atual
df['faixa_campaign'] = pd.cut(df['campaign'], bins=[0, 1, 2, 3, 5, 10, 100], labels=['1 contato', '2 contatos', '3 contatos', '4-5 contatos', '6-10 contatos', '>10 contatos'])
campaign_conv = df.groupby('faixa_campaign', observed=False)['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
campaign_conv['Taxa_Conversao'] = campaign_conv['Taxa_Conversao'] * 100
print(campaign_conv)

print("\n=== 13. MÉDIA DE DURAÇÃO DA LIGAÇÃO (DURATION IN SECONDS) ===")
duration_stats = df.groupby('deposit')['duration'].agg(['mean', 'median'])
print(duration_stats)

# DIMENSÃO 4: HISTÓRICO DE ENGAJAMENTO PRÉVIO

print("\n=== 14. IMPACTO DO RESULTADO DA CAMPANHA ANTERIOR (POUTCOME) ===")
poutcome_conv = df.groupby('poutcome')['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
poutcome_conv['Taxa_Conversao'] = poutcome_conv['Taxa_Conversao'] * 100
print(poutcome_conv.sort_values(by='Taxa_Conversao', ascending=False))

print("\n=== 15. IMPACTO DE TER SIDO CONTACTADO ANTERIORMENTE (PREVIOUS) ===")
df['foi_contactado_antes'] = df['previous'].apply(lambda x: 'Sim' if x > 0 else 'Não')
prev_conv = df.groupby('foi_contactado_antes')['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
prev_conv['Taxa_Conversao'] = prev_conv['Taxa_Conversao'] * 100
print(prev_conv)

# COMPLEMENTO: ANÁLISE DE DAY E PDAYS

print("\n=== 16. IMPACTO DO DIA DO MÊS (DAY) ===")
# Agrupando os dias em início (1-10), meio (11-20) e fim do mês (21-31)
df['periodo_mes'] = pd.cut(df['day'], bins=[0, 10, 20, 31], labels=['Início (1-10)', 'Meio (11-20)', 'Fim (21-31)'])
day_conv = df.groupby('periodo_mes', observed=False)['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
day_conv['Taxa_Conversao'] = day_conv['Taxa_Conversao'] * 100
print(day_conv)

print("\n=== 17. IMPACTO DOS DIAS DESDE ÚLTIMO CONTATO (PDAYS) ===")
# pdays == -1 significa que nunca foi contatado antes
df['status_recencia'] = pd.cut(
    df['pdays'], 
    bins=[-2, 0, 90, 180, 360, 1000], 
    labels=['Nunca contatado (-1)', 'Até 3 meses', '3 a 6 meses', '6 meses a 1 ano', 'Mais de 1 ano']
)
pdays_conv = df.groupby('status_recencia', observed=False)['target'].agg(['count', 'mean']).rename(columns={'count': 'Total', 'mean': 'Taxa_Conversao'})
pdays_conv['Taxa_Conversao'] = pdays_conv['Taxa_Conversao'] * 100
print(pdays_conv)