from datetime import datetime
from src.transform.dims import (
    upsert_dim_date,
    upsert_dim_product,
    upsert_dim_customer,
    upsert_dim_territory
)
from src.transform.facts import (
    load_fact_sales_internet
)

def main():
    # Gera um identificador único para esta execução
    batch_id = datetime.now().strftime('%Y%m%d%H%M%S')

    print("🔹 Iniciando carga das dimensões...")

    try:
        upsert_dim_date()
        upsert_dim_product()
        upsert_dim_customer()
        upsert_dim_territory()
        print("✅ Todas as dimensões foram carregadas com sucesso!\n")
    except Exception as e:
        print("❌ Erro ao carregar dimensões:", e)
        return

    print("🔹 Iniciando carga das tabelas fato...")

    try:
        load_fact_sales_internet(batch_id)
        print("✅ Tabela fato carregada com sucesso!")
    except Exception as e:
        print("❌ Erro ao carregar tabela fato:", e)
        return

    print("\n🏁 ETL concluída com sucesso!")

if __name__ == "__main__":
    main()
