import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

# 1) Conexão
load_dotenv()
PG_DSN = os.getenv("PG_DSN")  # ex: postgresql+psycopg2://user:pass@localhost:5432/adw
if not PG_DSN:
    raise RuntimeError("Variável PG_DSN não encontrada no .env. Ex: PG_DSN=postgresql+psycopg2://user:pass@localhost:5432/adw")
engine = create_engine(PG_DSN, future=True)

# 2) Mapeamento dos seus arquivos
BASE = "data/raw"
CSV_FILES = {
    "calendar": os.path.join(BASE, "AdventureWorks_Calendar.csv"),
    "customers": os.path.join(BASE, "AdventureWorks_Customers.csv"),
    "products": os.path.join(BASE, "AdventureWorks_Products.csv"),
    "product_categories": os.path.join(BASE, "AdventureWorks_Product_Categories.csv"),
    "product_subcategories": os.path.join(BASE, "AdventureWorks_Product_Subcategories.csv"),
    "territories": os.path.join(BASE, "AdventureWorks_Territories.csv"),
    "sales_2015": os.path.join(BASE, "AdventureWorks_Sales_2015.csv"),
    "sales_2016": os.path.join(BASE, "AdventureWorks_Sales_2016.csv"),
    "sales_2017": os.path.join(BASE, "AdventureWorks_Sales_2017.csv"),
    "returns": os.path.join(BASE, "AdventureWorks_Returns.csv"),
}

# 3) Leitura robusta (tenta utf-8-sig; se falhar, usa latin1; sniff de separador)
def read_csv_safely(path):
    # tenta combinações comuns em CSVs do Windows/Kaggle
    encodings = ["utf-8-sig", "cp1252", "latin1"]
    seps = [";", ","]
    last_err = None
    for enc in encodings:
        for sep in seps:
            try:
                return pd.read_csv(path, sep=sep, encoding=enc, engine="python")
            except Exception as e:
                last_err = e
                continue
    raise RuntimeError(f"Falha ao ler {path}. Último erro: {last_err}")


def load_to_stg(table_name, df):
    df.to_sql(table_name, engine, schema="stg", if_exists="replace", index=False)
    print(f"Loaded stg.{table_name}: {len(df)} rows")

def main():
    # Calendar -> stg.date
    if os.path.exists(CSV_FILES["calendar"]):
        df = read_csv_safely(CSV_FILES["calendar"])
        load_to_stg("date", df)
    else:
        print("Arquivo não encontrado:", CSV_FILES["calendar"])

    # Customers -> stg.customers
    if os.path.exists(CSV_FILES["customers"]):
        df = read_csv_safely(CSV_FILES["customers"])
        load_to_stg("customers", df)

    # Products/Hierarchy -> stg.products / stg.product_categories / stg.product_subcategories
    for key, stg_table in [
        ("products", "products"),
        ("product_categories", "product_categories"),
        ("product_subcategories", "product_subcategories"),
    ]:
        if os.path.exists(CSV_FILES[key]):
            df = read_csv_safely(CSV_FILES[key])
            load_to_stg(stg_table, df)

    # Territories -> stg.territories
    if os.path.exists(CSV_FILES["territories"]):
        df = read_csv_safely(CSV_FILES["territories"])
        load_to_stg("territories", df)

    # Sales (2015/2016/2017) -> unifica em stg.internet_sales
    sales_frames = []
    for key in ["sales_2015", "sales_2016", "sales_2017"]:
        if os.path.exists(CSV_FILES[key]):
            df = read_csv_safely(CSV_FILES[key])
            sales_frames.append(df)
    if sales_frames:
        sales = pd.concat(sales_frames, ignore_index=True)
        load_to_stg("internet_sales", sales)
    else:
        print("Nenhum arquivo de vendas encontrado (2015/2016/2017).")

    # Returns -> stg.returns
    if os.path.exists(CSV_FILES["returns"]):
        df = read_csv_safely(CSV_FILES["returns"])
        load_to_stg("returns", df)

if __name__ == "__main__":
    main()
