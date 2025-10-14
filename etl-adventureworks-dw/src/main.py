from datetime import datetime
from src.transform.dims import (
    upsert_dim_date,
    upsert_dim_product,
    upsert_dim_customer,
    upsert_dim_territory
    # adicione outras dimensões se existirem
)
from src.transform.facts import (
    load_fact_sales_internet,
    load_fact_sales_reseller,
    load_fact_sales_reasons
)

# Gera um batch_id único baseado no timestamp
batch_id = datetime.now().strftime('%Y%m%d%H%M%S')

if __name__ == "__main__":
    print("🔹 Iniciando carga das dimensões...")
    upsert_dim_date()
    upsert_dim_product()
    upsert_dim_customer()
    upsert_dim_territory()
    # ... outras dimensões

    print("🔹 Iniciando carga dos fatos...")
    load_fact_sales_internet(batch_id)
    load_fact_sales_reseller(batch_id)
    load_fact_sales_reasons()

    print("✅ ETL concluída com sucesso.")
