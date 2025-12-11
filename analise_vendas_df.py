import pandas as pd

pd.set_option("display.width", None)
pd.set_option("display.max_colwidth", None)

# Criacao do DataFrame
df = pd.read_csv(r"D:\Users\PICHAU\Documents\Estudo\projetos_analise_de_dados\projeto_1\Brazilian E-Commerce Public Dataset by Olist.csv")

# Vizualizacao inicial do Dataframe
print(df.head().to_string())
print(df.tail().to_string())
print(df.info())

# Estatisticas basicas do df
print(df.describe())
print("Max price: ", df["price"].max())
print("Min price: ", df["price"].min())
print("Mean price: ", df["price"].mean())
print("Median price: ", df["price"].median())
print("Mode price: ", df["price"].mode()[0])
print("Std price: ", df["price"].std())
print("Contagem de nulos:")
print(df.isnull().sum())
print("Contagem de duplicados:")
print(df.duplicated().sum())

# Tratamento de dados
df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'],format='%Y-%m-%d %H:%M:%S', errors='coerce')
df['year'] = df['order_purchase_timestamp'].dt.year
df['month'] =  df['order_purchase_timestamp'].dt.month
df['year_month'] = df['order_purchase_timestamp'].dt.to_period('M').astype(str)

# Analise de vendas por categoria
print("\nContagem de pedidos por categoria")
print(df.groupby('product_category_name')['order_id'].nunique().sort_values(ascending=False))
print("\nMedia de precos nas vendas por categoria")
print(df.groupby('product_category_name')['price'].mean().sort_values(ascending=False))

# Analise temporal de vendas por categoria
top5_products_month = (
    df.groupby(['year_month', 'product_category_name'])['order_id']
    .nunique()
    .reset_index()
    .sort_values(['year_month','order_id'], ascending=[True, False])
    .groupby('year_month')
    .head(5)
)
print("\nProdutos mais vendidos por mes: \n", top5_products_month)

# Correlacao entre os dados
orders_per_category = df.groupby('product_category_name')['order_id'].nunique()
avg_price_per_category = df.groupby('product_category_name')['price'].mean()

analysis_df = pd.DataFrame({
    'count_orders': orders_per_category,
    'avg_price': avg_price_per_category
})

print('\nCorrelacao entre preco de produto e numero de pedidos: \n', analysis_df.corr())



