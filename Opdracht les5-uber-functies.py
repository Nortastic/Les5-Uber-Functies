#Welkomstbericht
print("\nWelkom bij Uber! Waar gaat de reis nu heen met één van onze geweldige diensten? De keuze bestaat uit: ")
print("1. Uber black")
print("2. Uber Van")
print("3. Uber X")

#Diensten inclusief prijs.
diensten = [
    {"naam": "uber black", "prijs": 2.00},
    {"naam": "uber Van", "prijs": 3.50},
    {"naam": "uber X", "prijs": 1.50}
]

#Functie om welke dienst op te vragen
def vraag_uber_keuze():
    while True:
        keuze_gebruiker = input("Kies uw dienst uit 1, 2 of 3: ")

        if keuze_gebruiker in ["1", "2", "3"]:
            return int(keuze_gebruiker)
        else:
            print("Ongeldige keuze! Probeer opnieuw.\n")


#Functie om Kilometers op te vragen
def vraag_kilometers():
    while True:
        try:
            kilometers = float(input("Hoeveel kilometers moet er gereden worden? "))
            if kilometers > 0:
                return kilometers
            else:
                print("De kilometers moeten groter zijn dan 0, probeer het nogmaals alstublieft!")
        except ValueError:
            print("Ongeldige invoer! Vul een getal in.\n")



#Hoofdprogramma uitwerking met herhaling
def start_rit():
    while True:
        keuze_dienst = vraag_uber_keuze()
        kilometers = vraag_kilometers()

        dienst_uber = diensten[keuze_dienst - 1]
        totale_kosten = dienst_uber["prijs"] * kilometers

        print(f"\nUw rit met {dienst_uber['naam']} kost: €{totale_kosten:.2f}")


 # Vraag of klant opnieuw wil
        antwoord = input("\nWil je een nieuwe rit voor later? (ja/nee): ").lower()
        if antwoord == "nee":
            print("Bedankt voor het kiezen voor Uber en tot de volgende keer!")
            break
        elif antwoord != "ja":
            print("Ongeldige keuze, programma wordt afgesloten.")
            break


# Start het programma
start_rit()

