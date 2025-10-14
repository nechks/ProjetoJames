from sqlalchemy import text
from src.utils.db import engine

def load_fact_sales_internet(batch_id):
    """
    Carrega a tabela fato principal (Vendas pela Internet)
    """
    print("💸 Carregando tabela fato: FactSalesInternet...")

    query = text("""
        INSERT INTO dw.fact_sales_internet (
            order_date_key,
            product_key,
            customer_key,
            territory_key,
            order_quantity,
            unit_price,
            discount_amount,
            tax_amt,
            freight,
            total_product_cost,
            sales_amount,
            gross_profit,
            batch_id
        )
        SELECT
            TO_CHAR(s."OrderDate", 'YYYYMMDD')::integer AS order_date_key,
            s."ProductKey",
            s."CustomerKey",
            t."TerritoryKey",
            COALESCE(s."OrderQuantity", 0) AS order_quantity,
            COALESCE(s."UnitPrice", 0)::NUMERIC(19,4) AS unit_price,
            COALESCE(s."DiscountAmount", 0)::NUMERIC(19,4) AS discount_amount,
            COALESCE(s."TaxAmt", 0)::NUMERIC(19,4) AS tax_amt,
            COALESCE(s."Freight", 0)::NUMERIC(19,4) AS freight,
            COALESCE(s."TotalProductCost", 0)::NUMERIC(19,4) AS total_product_cost,
            COALESCE(s."SalesAmount", 0)::NUMERIC(19,4) AS sales_amount,
            (COALESCE(s."SalesAmount",0) - COALESCE(s."TotalProductCost",0))::NUMERIC(19,4) AS gross_profit,
            :batch_id
        FROM stg.internet_sales s
        LEFT JOIN dw.dim_territory t
            ON s."Territory" = t."Region"
        WHERE s."OrderDate" IS NOT NULL
        ON CONFLICT DO NOTHING;
    """)

    with engine.begin() as conn:
        conn.execute(query, {"batch_id": batch_id})

    print("✅ FactSalesInternet carregada com sucesso!")
