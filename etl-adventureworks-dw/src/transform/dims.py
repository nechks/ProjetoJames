from sqlalchemy import text
from src.utils.db import engine


# ==============================
# DIM_DATE
# ==============================
def upsert_dim_date():
    print("📅 Carregando dimensão: DimDate...")
    query = text("""
        SET datestyle = 'MDY';
        INSERT INTO dw.dim_date (
            date_sk, full_date, day, month, month_name, quarter, year, is_weekend
        )
        SELECT
            TO_CHAR(CAST("Date" AS DATE), 'YYYYMMDD')::INTEGER AS date_sk,
            CAST("Date" AS DATE) AS full_date,
            EXTRACT(DAY FROM CAST("Date" AS DATE))::SMALLINT AS day,
            EXTRACT(MONTH FROM CAST("Date" AS DATE))::SMALLINT AS month,
            TO_CHAR(CAST("Date" AS DATE), 'Month') AS month_name,
            EXTRACT(QUARTER FROM CAST("Date" AS DATE))::SMALLINT AS quarter,
            EXTRACT(YEAR FROM CAST("Date" AS DATE))::INT AS year,
            (EXTRACT(DOW FROM CAST("Date" AS DATE)) IN (0,6)) AS is_weekend
        FROM stg.date
        ON CONFLICT (date_sk) DO NOTHING;
    """)

    with engine.begin() as conn:
        conn.execute(query)

    print("✅ DimDate carregada com sucesso!\n")


# ==============================
# DIM_PRODUCT
# ==============================
def upsert_dim_product():
    print("🧩 Carregando dimensão: DimProduct...")

    query = text("""
        INSERT INTO dw.dim_product (
            product_alt_id, product_name, model_name, color, size, style,
            cost, price, subcategory_name, category_name
        )
        SELECT
            p."ProductKey" AS product_alt_id,
            p."ProductName",
            p."ModelName",
            p."ProductColor",
            p."ProductSize",
            p."ProductStyle",
            p."ProductCost",
            p."ProductPrice",
            sc."SubcategoryName",
            c."CategoryName"
        FROM stg.products p
        LEFT JOIN stg.product_subcategories sc ON p."ProductSubcategoryKey" = sc."ProductSubcategoryKey"
        LEFT JOIN stg.product_categories c ON sc."ProductCategoryKey" = c."ProductCategoryKey"
        ON CONFLICT (product_alt_id) DO NOTHING;
    """)

    with engine.begin() as conn:
        conn.execute(query)

    print("✅ DimProduct carregada com sucesso!\n")


# ==============================
# DIM_CUSTOMER
# ==============================
def upsert_dim_customer():
    print("👤 Carregando dimensão: DimCustomer...")

    query = text("""
        INSERT INTO dw.dim_customer (
            customer_alt_id, full_name, gender, marital_status, birth_date
        )
        SELECT
            c."CustomerKey" AS customer_alt_id,
            TRIM(c."FirstName" || ' ' || c."LastName") AS full_name,
            COALESCE(c."Gender", '') AS gender,
            COALESCE(c."MaritalStatus", '') AS marital_status,
            CAST(NULLIF(c."BirthDate", '') AS DATE) AS birth_date
        FROM stg.customers c
        ON CONFLICT (customer_alt_id) DO NOTHING;
    """)

    with engine.begin() as conn:
        conn.execute(query)

    print("✅ DimCustomer carregada com sucesso!\n")


# ==============================
# DIM_TERRITORY
# ==============================
def upsert_dim_territory():
    print("🌍 Carregando dimensão: DimTerritory...")

    query = text("""
        INSERT INTO dw.dim_territory (
            territory_alt_id, region, country, group_name
        )
        SELECT
            t."TerritoryKey" AS territory_alt_id,
            t."Region",
            t."Country",
            t."Group"
        FROM stg.territories t
        ON CONFLICT (territory_alt_id) DO NOTHING;
    """)

    with engine.begin() as conn:
        conn.execute(query)

    print("✅ DimTerritory carregada com sucesso!\n")
