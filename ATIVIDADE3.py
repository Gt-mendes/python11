print("=" * 50)
print("                Acesso ao cinema")
print("=" * 50)

idadeestudante = int(input("Digite a idade do estudante: "))
carteirinha = input("O estudante possui carteirinha escolar?(S/N): ")

if idadeestudante < 0:
    print("Idade inválida. Por favor, insira um valor real.")
if carteirinha == "S" or carteirinha == "s":
    print("Meia entrada premitida. Aproveite seu filme!")
else:
    print("Meia entrada negada. Pague o  valor inteiro do ingresso.")

print("=" * 50)