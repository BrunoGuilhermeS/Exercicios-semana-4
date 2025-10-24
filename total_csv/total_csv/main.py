import csv

INPUT_CSV = "vendas.csv"
OUTPUT_CSV = "vendas_total.csv"

with open(INPUT_CSV, "r", encoding="utf-8") as arq_entrada:
    leitor = csv.DictReader(arq_entrada)

    campos = ["Produto", "Quantidade", "Valor", "Total"]  # Campos da tabela para ser convertida

    with open(OUTPUT_CSV , mode='w', encoding="utf-8", newline='') as arq_saida:
        escritor = csv.DictWriter(arq_saida, fieldnames=campos) #Criando objeto
        escritor.writeheader()
        for row in leitor:
            quantidade = float(row.get("Quantidade", 0))
            valor = float(row.get("Valor", 0))
            total = quantidade * valor
            escritor.writerow({
                "Produto": row.get("Produto"),
                "Quantidade": quantidade,
                "Valor": valor,
                "Total": f"{total:.2f}"
            })

print(f"Arquivo '{OUTPUT_CSV}' gerado com sucesso!")