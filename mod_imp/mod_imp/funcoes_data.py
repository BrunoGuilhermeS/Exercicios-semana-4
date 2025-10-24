from datetime import datetime, timedelta

def data_atual():
    return datetime.now().strftime("%d/%m/%Y")

def adicionar_dias(qtd_dias):
    nova_data = datetime.now() + timedelta(days=qtd_dias)
    return nova_data.strftime("%d/%m/%Y")
