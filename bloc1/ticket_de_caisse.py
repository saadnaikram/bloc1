article=input("Article:")
prix=float(input("Prix:"))
quantite=int(input("Quantite:"))
remise=float(input("Remise en %:"))
total=prix*quantite
r=total*remise/100
print(quantite*article)
print("Total:",total)
print("Remise:",r)
print("A payer:",total-r)