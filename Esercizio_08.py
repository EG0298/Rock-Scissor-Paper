"""
Sviluppa un'applicazione secondo i seguenti criteri:
● Richiedi in input il nome di giocatore1
● Richiedi in input il nome di giocatore2
● Richiedi in input a giocatore1 la sua scelta (no validazione) tra:
◦ S - sasso
◦ C - carta
◦ F - forbici
● Richiedi in input a giocatore2 la sua scelta (no validazione) tra:
◦ S - sasso
◦ C - carta
◦ F - forbici
● Effettua gli opportuni controlli per determinare il risultato:
◦ sasso batte forbici
◦ carta batte sasso
◦ forbici battono carta
◦ parità
● Ritorna in output il nome del vincitore oppure un messaggio indicante la parità
"""

# Richiesta nomi giocatori
giocatore1 = input("Inserisci il nome del giocatore 1: ")
giocatore2 = input("Inserisci il nome del giocatore 2: ")

# Scelte dei giocatori (nessuna validazione richiesta)
scelta1 = input(f"{giocatore1}, scegli (S = sasso, C = carta, F = forbici): ").upper()
scelta2 = input(f"{giocatore2}, scegli (S = sasso, C = carta, F = forbici): ").upper()

# Logica del gioco
if scelta1 == scelta2:
    print("Parità! Avete scelto la stessa cosa.")
else:
    if (
        (scelta1 == "S" and scelta2 == "F") or
        (scelta1 == "C" and scelta2 == "S") or
        (scelta1 == "F" and scelta2 == "C")
    ):
        print(f"Vince {giocatore1}!")
    else:
        print(f"Vince {giocatore2}!")
