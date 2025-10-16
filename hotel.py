# Basisklasse für Zimmer
class Zimmer:
    def __init__(self, zimmernummer, preis):
        self.zimmernummer = zimmernummer
        self.preis = preis
        self.istVerfügbar = True  # Zu Beginn sind alle Zimmer verfügbar
    
    def __str__(self):
        return f"Zimmer {self.zimmernummer} - Preis: {self.preis}€, Verfügbar: {'Ja' if self.istVerfügbar else 'Nein'}"

# Abgeleitete Klassen
class Einzelzimmer(Zimmer):
    def __init__(self, zimmernummer):
        super().__init__(zimmernummer, preis=50)

class Doppelzimmer(Zimmer):
    def __init__(self, zimmernummer):
        super().__init__(zimmernummer, preis=80)

class Suite(Zimmer):
    def __init__(self, zimmernummer):
        super().__init__(zimmernummer, preis=150)

# Benutzerklasse
class Benutzer:
    def __init__(self, name):
        self.name = name
        self.reservierungen = []  # Liste von Reservierungen
    
    def __str__(self):
        return f"Benutzer: {self.name}"

# Reservierungsklasse
class Reservierung:
    def __init__(self, benutzer, zimmer, anzahlNächte):
        self.benutzer = benutzer
        self.zimmer = zimmer
        self.anzahlNächte = anzahlNächte
        zimmer.istVerfügbar = False  # Sobald eine Reservierung erfolgt, wird das Zimmer blockiert
    
    def __str__(self):
        return f"Reservierung: {self.zimmer.zimmernummer} für {self.benutzer.name} für {self.anzahlNächte} Nächte"

# Hotelverwaltungssystem
class Hotel:
    def __init__(self):
        self.zimmer_liste = []  # Liste aller Zimmer
    
    def fügeZimmerHinzu(self, zimmer):
        self.zimmer_liste.append(zimmer)
    
    def zeigeVerfügbareZimmer(self):
        verfügbare_zimmer = [zimmer for zimmer in self.zimmer_liste if zimmer.istVerfügbar]
        if verfügbare_zimmer:
            print("Verfügbare Zimmer:")
            for zimmer in verfügbare_zimmer:
                print(zimmer)
        else:
            print("Keine Zimmer verfügbar.")
    
    def bucheZimmer(self, benutzer, zimmernummer, anzahlNächte):
        for zimmer in self.zimmer_liste:
            if zimmer.zimmernummer == zimmernummer and zimmer.istVerfügbar:
                reservierung = Reservierung(benutzer, zimmer, anzahlNächte)
                benutzer.reservierungen.append(reservierung)
                print(f"Zimmer {zimmernummer} wurde erfolgreich für {benutzer.name} gebucht.")
                return
        print(f"Zimmer {zimmernummer} ist entweder nicht verfügbar oder existiert nicht.")
    
    def storniereBuchung(self, benutzer, zimmernummer):
        for reservierung in benutzer.reservierungen:
            if reservierung.zimmer.zimmernummer == zimmernummer:
                reservierung.zimmer.istVerfügbar = True
                benutzer.reservierungen.remove(reservierung)
                print(f"Buchung für Zimmer {zimmernummer} wurde storniert.")
                return
        print(f"Keine Buchung für Zimmer {zimmernummer} gefunden.")
