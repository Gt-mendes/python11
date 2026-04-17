print("=" * 40)
print("         Classificador de nota")
print("=" * 40)

notaaluno = float(input("Digite a nota do aluno: "))

if notaaluno >= 9.0 :
    print("Nota A")
elif notaaluno >= 7.0 and notaaluno < 9.0 :
    print("Nota B")
elif notaaluno >= 5.0 and notaaluno <7.0 :
    print("Nota C")
else :
    print("Nota D")