import ipaddress
from socket import socket, AF_INET, SOCK_STREAM
from sys import argv
import time
import ipaddress

if len(argv) > 1:
    cible = argv[1]
else:
    cible = input("Entrez l'adresse IP de la cible : ")

while True:
    try:
        ipaddress.ip_address(cible)
        break
    except ValueError:
        print("Adresse IP invalide")
        cible = input("Entrez l'adresse IP de la cible : ")

nb_ports_ouverts = 0 
durée = time.perf_counter()
for port in range(1, 1025):
    prise = socket(AF_INET, SOCK_STREAM)
    prise.settimeout(0.3)
    resultat = prise.connect_ex((cible, port))
    if resultat == 0:
        print("Port", port, "est ouvert")
        nb_ports_ouverts += 1
    prise.close()
durée = time.perf_counter() - durée
print("Nombre de ports ouverts :", nb_ports_ouverts)
print(f"Durée du scan : {durée:.2f} secondes")