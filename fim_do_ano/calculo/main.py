from datetime import datetime

def validar_data(data_str, formato='%d/%m/%Y'):
    try:
        datetime.strptime(data_str, formato)
        return True
    except ValueError:
        return False

def dias_faltantes(data_inf):

    ano_atual = datetime.now().year # pego o ano atual
    ultimo_dia_ano = datetime(ano_atual, 12, 31) # crio variable com o ultimo dia do ano
    diferenca = ultimo_dia_ano - data_inf # calculo a diferença
    return diferenca

while True:
    data_input = input("Digite a data no formato dd/mm/yyyy: ")
    if validar_data(data_input):
        data_convertida = datetime.strptime(data_input, "%d/%m/%Y")
        print(f"Data válida: {data_input}")
        break
    else:
        print("Data inválida! Tente novamente.")

print(f"Faltam {dias_faltantes(data_convertida)} dias para o último dia do ano!")



