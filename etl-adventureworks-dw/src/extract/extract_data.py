import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
import pandas as pd
from sqlalchemy import text
from src.utils.db import engine  # importa a conexão

# ------------------------------
# EXTRACT PRODUCTS
# ------------------------------
def extract_products():
    query = text("""
        SELECT
            "ProductKey",
            "ProductSubcategoryKey",
            "ProductSKU",
            "ProductName",
            "ModelName",
            "ProductDescription",
            "ProductColor"
        FROM stg.products
        WHERE "ProductKey" IS NOT NULL;
    """)
    with engine.connect() as conn:
        df = pd.read_sql(query, conn)
    print(f"✅ Produtos extraídos: {len(df)} linhas")
    return df

# ------------------------------
# EXTRACT PRODUCT SUBCATEGORIES
# ------------------------------
def extract_product_subcategories():
    query = text("""
        SELECT
            "ProductSubcategoryKey",
            "SubcategoryName",
            "ProductCategoryKey"
        FROM stg.product_subcategories;
    """)
    with engine.connect() as conn:
        df = pd.read_sql(query, conn)
    print(f"✅ Subcategorias extraídas: {len(df)} linhas")
    return df

# ------------------------------
# EXTRACT PRODUCT CATEGORIES
# ------------------------------
def extract_product_categories():
    query = text("""
        SELECT
            "ProductCategoryKey",
            "CategoryName"
        FROM stg.product_categories;
    """)
    with engine.connect() as conn:
        df = pd.read_sql(query, conn)
    print(f"✅ Categorias extraídas: {len(df)} linhas")
    return df

# ------------------------------
# EXTRACT TERRITORIES
# ------------------------------
def extract_territories():
    query = text("""
        SELECT
            split_part("SalesTerritoryKey,Region,Country,Continent", ',', 1)::int AS "SalesTerritoryKey",
            split_part("SalesTerritoryKey,Region,Country,Continent", ',', 2) AS "Region",
            split_part("SalesTerritoryKey,Region,Country,Continent", ',', 3) AS "Country",
            split_part("SalesTerritoryKey,Region,Country,Continent", ',', 4) AS "Continent"
        FROM stg.territories;
    """)
    with engine.connect() as conn:
        df = pd.read_sql(query, conn)
    print(f"✅ Territórios extraídos: {len(df)} linhas")
    return df


# ------------------------------
# EXTRACT INTERNET SALES
# ------------------------------
def extract_internet_sales():
    query = text("""
        SELECT
            "OrderDate",
            "StockDate",
            "OrderNumber",
            "ProductKey",
            "CustomerKey",
            "Territory",
            "Region",
            "Country",
            "OrderQuantity",
            "UnitPrice",
            "DiscountAmount",
            "TaxAmt",
            "Freight",
            "TotalProductCost"
        FROM stg.internet_sales;
    """)
    with engine.connect() as conn:
        df = pd.read_sql(query, conn)
    print(f"✅ Internet Sales extraídas: {len(df)} linhas")
    return df

# ------------------------------
# EXTRACT DATE
# ------------------------------
def extract_date():
    query = text("""
        SELECT *
        FROM stg.date;
    """)
    with engine.connect() as conn:
        df = pd.read_sql(query, conn)
    print(f"✅ Datas extraídas: {len(df)} linhas")
    return df


# ------------------------------
# EXECUÇÃO PRINCIPAL
# ------------------------------
if __name__ == "__main__":
    print("🔹 Iniciando extração de dados...")

    df_prod = extract_products()
    df_sub = extract_product_subcategories()
    df_cat = extract_product_categories()
    df_terr = extract_territories()
    df_sales = extract_internet_sales()
    df_date = extract_date()

    print("✅ Extração concluída com sucesso!")
