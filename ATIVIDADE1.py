print("=" * 40)
print("          Radar de Velocidade")
print("=" * 40)

velocidadeCarro = int(input("Digite a velocidade do carro(km/h): "))

if velocidadeCarro > 80:
    print("Você foi multado!")
elif velocidadeCarro < 0:
    print("Velocidade inválida. Por favor, insira um valor real.")
else:
    print("Velocidade permitida. Dirija com segurança!")