porostokat={"szer": input("Podaj szerokosc prostokata: "), 
            "wys": input("Podaj wysokosc prostokata: ")}
prosotokat={"obwod": 2*(int(porostokat["szer"])+int(porostokat["wys"]))}
print("Obwod prostokąta o bokach " + porostokat["szer"] + " i " + porostokat["wys"] + " wynosi: " + str(prosotokat["obwod"]) + ".")