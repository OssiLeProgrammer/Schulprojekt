from hotel import *

# Hotel erstellen
hotel = Hotel()

# Zimmer hinzufügen
hotel.fügeZimmerHinzu(Einzelzimmer(101))
hotel.fügeZimmerHinzu(Doppelzimmer(102))
hotel.fügeZimmerHinzu(Suite(201))

# Benutzer erstellen
benutzer = Benutzer("Max Mustermann")

# Verfügbare Zimmer anzeigen
hotel.zeigeVerfügbareZimmer()

# Buchung durchführen
hotel.bucheZimmer(benutzer, 102, 3)

# Verfügbare Zimmer nach der Buchung anzeigen
hotel.zeigeVerfügbareZimmer()

# Buchung stornieren
hotel.storniereBuchung(benutzer, 102)

# Verfügbare Zimmer nach der Stornierung anzeigen
hotel.zeigeVerfügbareZimmer()
