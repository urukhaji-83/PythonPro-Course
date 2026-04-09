user=(input("Czy masz prawko? (tak/nie) :"), input("Ile masz lat? :"))
if user[0] == "tak" and int(user[1]) >= 18:
    bull = True
else:    bull = False
print(bull)