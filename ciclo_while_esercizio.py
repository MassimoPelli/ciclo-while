#Chiede all’utente di inserire un numero positivo. 
#Continua a chiedere finché l’utente non inserisce un numero positivo (> 0). 
#Quando il numero è positivo, stampa: "Hai inserito il numero positivo: X" e termina

n = int(input("Inserisci un numero positivo: "))
while n <= 0:
    n = int(input("Inserisci un numero positivo: "))
print(f"Hai inserito il numero positivo: {n}")