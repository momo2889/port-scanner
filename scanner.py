import ipaddress
from socket import socket, AF_INET, SOCK_STREAM
from sys import argv
import time
from concurrent.futures import ThreadPoolExecutor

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


def scan_port(cible, port):
    prise = socket(AF_INET, SOCK_STREAM)
    prise.settimeout(0.5)
    resultat = prise.connect_ex((cible, port))
    if resultat != 0:
        return None
    try:
        banniere = prise.recv(1024).decode(errors="ignore").strip()
    except OSError:
        banniere = ""
    prise.close()
    return port, banniere

time_debut = time.perf_counter()

with ThreadPoolExecutor(max_workers=100) as executor:
    resultats= list(executor.map(lambda port: scan_port(cible, port), range(1, 1025)))
ports_ouverts = [r for r in resultats if r is not None]
time_fin = time.perf_counter()
nb_ports_ouverts = len(ports_ouverts)
for port, banniere in ports_ouverts:
    print(f"Port {port} ouvert : {banniere}")
print(f"Nombre de ports ouverts : {nb_ports_ouverts}")
print(f"Durée du scan : {time_fin - time_debut:.2f} secondes")