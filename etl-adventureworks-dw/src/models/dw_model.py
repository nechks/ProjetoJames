from sqlalchemy import text
from src.utils.db import engine

class DWModel:
    """Classe responsável por criar toda a estrutura do Data Warehouse."""

    def __init__(self):
        self.engine = engine

    def create_schema(self):
        """Cria o schema dw se ainda não existir."""
        with self.engine.begin() as conn:
            conn.execute(text("CREATE SCHEMA IF NOT EXISTS dw;"))
        print("ℹ️ Schema 'dw' verificado/criado com sucesso.\n")

    def create_tables(self):
        """Cria todas as tabelas do DW conforme o modelo."""
        tables = {
            "dim_date": """
                CREATE TABLE IF NOT EXISTS dw.dim_date (
                    date_sk        INTEGER PRIMARY KEY,
                    full_date      DATE NOT NULL,
                    day            SMALLINT,
                    month          SMALLINT,
                    month_name     VARCHAR(20),
                    quarter        SMALLINT,
                    year           INT,
                    is_weekend     BOOLEAN
                );
            """,

            "dim_product": """
                CREATE TABLE IF NOT EXISTS dw.dim_product (
                    product_sk          BIGSERIAL PRIMARY KEY,
                    product_alt_id      INT UNIQUE NOT NULL,
                    product_name        TEXT,
                    model_name          TEXT,
                    color               TEXT,
                    size                TEXT,
                    style               TEXT,
                    cost                NUMERIC(19,4),
                    price               NUMERIC(19,4),
                    subcategory_name    TEXT,
                    category_name       TEXT
                );
            """,

            "dim_customer": """
                CREATE TABLE IF NOT EXISTS dw.dim_customer (
                    customer_sk     BIGSERIAL PRIMARY KEY,
                    customer_alt_id INT UNIQUE NOT NULL,
                    full_name       TEXT,
                    email           TEXT,
                    gender          TEXT,
                    birth_date      DATE,
                    age_group       TEXT,
                    marital_status  TEXT,
                    income_group    TEXT
                );
            """,

            "dim_territory": """
                CREATE TABLE IF NOT EXISTS dw.dim_territory (
                    territory_sk    BIGSERIAL PRIMARY KEY,
                    territory_alt_id INT UNIQUE NOT NULL,
                    region          TEXT,
                    country         TEXT,
                    continent       TEXT
                );
            """,

            "fact_sales": """
                CREATE TABLE IF NOT EXISTS dw.fact_sales (
                    sales_sk            BIGSERIAL PRIMARY KEY,
                    date_sk             INTEGER REFERENCES dw.dim_date(date_sk),
                    customer_sk         BIGINT REFERENCES dw.dim_customer(customer_sk),
                    product_sk          BIGINT REFERENCES dw.dim_product(product_sk),
                    territory_sk        BIGINT REFERENCES dw.dim_territory(territory_sk),
                    sales_order_number  TEXT,
                    sales_line_number   INT,
                    channel             TEXT,
                    order_quantity      INT,
                    unit_price          NUMERIC(19,4),
                    discount_amount     NUMERIC(19,4),
                    tax_amount          NUMERIC(19,4),
                    freight_amount      NUMERIC(19,4),
                    total_product_cost  NUMERIC(19,4),
                    sales_amount        NUMERIC(19,4),
                    gross_profit        NUMERIC(19,4),
                    etl_batch_id        TEXT
                );
            """
        }

        with self.engine.begin() as conn:
            for name, ddl in tables.items():
                conn.execute(text(ddl))
                print(f"✅ Tabela dw.{name} criada/verificada com sucesso.")
        print("\n🏁 Estrutura do Data Warehouse pronta!\n")

    def recreate_all(self):
        """Apaga e recria todas as tabelas do DW."""
        with self.engine.begin() as conn:
            conn.execute(text("DROP SCHEMA IF EXISTS dw CASCADE;"))
        print("🧹 Schema 'dw' limpo!")
        self.create_schema()
        self.create_tables()
