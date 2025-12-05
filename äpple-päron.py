axel_kostnad = 7
petra_kostnad = 13

go_again = True

while go_again == True:
    axel_mängd = int(input("Hur många säljer Axel?: "))
    petra_mängd = int(input("Hur många säljer Petra?: "))

    axel_kännat = axel_kostnad * axel_mängd
    petra_kännat = petra_kostnad * petra_mängd

    print(f"Axel kännade {axel_kännat}kr")
    print(f"Petra kännade {petra_kännat}kr")

    if axel_kännat > petra_kännat:
        print("Axel kännade mest så han vann!")
        print(f"Axel kännade {axel_kännat - petra_kännat}kr mer än Petra!")

    elif petra_kännat > axel_kännat:
        print("Petra kännade mest så hon vann!")
        print(f"Petra kännade {petra_kännat - axel_kännat}kr mer än Axel!")

    elif axel_kännat == petra_kännat:
        print(f"De kännade lika mycket pengar!")

    quit_again = input("Vill du köra igen? j/n: ")

    if quit_again == "Nej".lower():
        go_again = False
