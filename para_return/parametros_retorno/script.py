def calcular_media(list):
    '''calcula a media dos números da lista'''
    soma = sum(list) #soma os numeros da lista
    media = soma / len(list) # Divide os números pelo tamanho da lista para obter a média
    return media # retorna a média

def maior_menor(list):
    '''Compara os números e identifica o menor e o maior'''
    maior = list[0]
    menor = list[0]
    for i in list:
        '''Faz a comparação entre os números da lista'''
        if i > maior:
            maior = i
        if i < menor:
            menor = i
    return maior, menor


lista_numeros = [
    10,
    24,
    52,
    33,
    99,
    73
]

print(calcular_media(lista_numeros))
print(maior_menor(lista_numeros))