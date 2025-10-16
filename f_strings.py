variable = 30
# Um eine Variable in einen String einzufügen, wurde bis jetzt + und str() verwendet
print("Die Variable hat den Wert " + str(variable) + ".")
# Doch das ist nicht die einzige Art um Variablen in Strings einzufügen. Es gibt auch die sog. F-Strings


# Syntax: f" Text {variable} Text. Hierbei stellt {variable} den String Form der Variable dar."
# Der F-String wird immer mit einem f"" vor dem String gekennzeichnet

# Beispiel 1 Zahlen:
variable = 10
print(f"Die Variable hat den Wert {variable}.")

# Die Expression innerhalb der Klammer kann auch modifiziert werden
print(f"Die Variable hat den Wert {variable * 2}.")

# Es können für die Variable auch Text eingesetzt werden.
variable = "Uwe"
print(f"Die Variable hat den Wert {variable}.")

# Im Zuge dessen können prinzipell alle Variablen Arten eigesetzt werden. Beispielsweise listen
liste = [1, 2, 3]
print(f"Die Variable hat den Wert {liste}.")