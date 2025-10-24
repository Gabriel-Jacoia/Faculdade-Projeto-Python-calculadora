#variavel 
saida = ""

#Funções das operaçoes matematicas
def adicao(num1,num2):
    return num1 + num2

def subtracao(num1,num2):
    return num1 - num2 

def multiplicacao(num1,num2):
    return num1 * num2

def divisao(num1,num2):
    if num1 == 0 or num2 ==0 :
        return "Não foi possivel realiza a divisão por 0"
    else:
        return num1 // num2

#Função calculadora 

def calculadora(num1,num2,operacao):
    if operacao == "+":
        return adicao(num1,num2)
    
    elif operacao == "-":
        return subtracao(num1,num2)
    
    elif operacao == "*":
        return multiplicacao(num1,num2)
        
    elif operacao == "/":
        return divisao(num1,num2)
    
    else:
        return "operação inválida"
# laço for usuario

while saida.lower() != "n":
    #Entrada dos numeros para o calculo e a operação desejada
    numero1 = int(input("Digite o primeiro numero: "))
    numero2 = int(input("Digite o segundo numero: "))
    op_matematica = input("Digite uma operação matematica (+, - , *, /): ")
    resultado = calculadora(numero1,numero2,op_matematica)
    print(f"Resultado da operação: {resultado}")
    
    #Condição para o encerramento do programa 
    saida = input("Deseja continuar? S/N: ")

print("Programa Encerrado")
