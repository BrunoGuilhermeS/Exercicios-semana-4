import funcoes_calculo
import funcoes_data

num1 = float(50)
num2 = float(5)
result = float(0)

result = funcoes_calculo.somar(num1, num2)
print(result)
result = funcoes_calculo.subtrair(num1, num2)
print(result)
result = funcoes_calculo.multiplicar(num1, num2)
print(result)
result = funcoes_calculo.dividir(num1, num2)
print(result)
result = funcoes_calculo.raiz(num1)
print(result)
result = funcoes_calculo.potencia(num1, num2)
print(round(result))
result = funcoes_calculo.resto(num1, num2)
print(result)

print(funcoes_data.data_atual())
print(funcoes_data.adicionar_dias(num1))