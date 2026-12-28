#1 
print(type(12))
print(type("12"))
print(type(12.5))
#2
n=input("son doublons:") #sans int()
print(n*2)
n=int(input("son doublons:")) #avec int()
print(n*2)
#3
a=1
b=2
c=a
a=b
b=c
print(a,b)