import re

def validar_email(email):
    padrao_email = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    validos = []
    invalidos = []

    for em in email:
        if re.match(padrao_email, em):
            validos.append(em)
        else:
            invalidos.append(em)

    with open("emails_validos.txt", "w", encoding="utf-8") as arq:
        for v in validos:
            arq.write(v + "\n")

    with open("emails_invalidos.txt", "w", encoding="utf-8") as arq:
        for inv in invalidos:
            arq.write(inv + "\n")

    print("Processamento concluído!")
    print(f"E-mails válidos: {len(validos)}")
    print(f"E-mails inválidos: {len(invalidos)}")

emails = [
    "usuario@dominio.com",
    "exemplo123@gmail.com",
    "teste@",
    "email.invalido.com",
    "contato@empresa.org",
    "nao@valido@teste.com",
    "fulano.silva@hotmail.com"
]

validar_email(emails)