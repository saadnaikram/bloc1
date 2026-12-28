article=input("Article:")
prix=float(input("Prix:"))
quantite=int(input("Quantite:"))
remise=float(input("Remise en %:"))
total=prix*quantite
r=total*remise/100
print(f"{quantite} * {article}")
print(f"Total: {total}")
print(f"Remise: {r}")
print(f"A payer: {total-r}")