print("=" * 50)
print("             Promoção - Frete Grátis")
print("=" * 50)

valorcompra = float(input("Digite o valor da compra: R$ "))
vip = str(input("O cliente é VIP? (S/N): "))

if valorcompra >= 100.0 or vip == "S" or vip == "s":
    print("Frete grátis autorizado. Aproveite seu desconto!")
else:
    print("Promoção negada. Torne se um cliente VIP ou aumente o valor da compra para R$ 100,00 para obter frete grátis.")

print("=" * 50)