peso = float(input("digite seu peso:"))
altura = float(input("digite sua altura:"))
idade = int(input("digite sua idade:"))

bmr = 10 * peso + 6.25 * altura - 5 * idade + 5

print(f"{bmr:.1f}")