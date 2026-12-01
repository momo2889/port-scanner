import ipaddress
from socket import socket, AF_INET, SOCK_STREAM
from sys import argv
import time
import ipaddress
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
    prise.close()
    return port if resultat == 0 else None
time_debut = time.perf_counter()

with ThreadPoolExecutor(max_workers=250) as executor:
    ports_ouverts = list(executor.map(lambda port: scan_port(cible, port), range(1, 65536)))
ports_ouverts = [port for port in ports_ouverts if port is not None]
time_fin = time.perf_counter()
nb_ports_ouverts = len(ports_ouverts)
print("Ports ouverts :", ports_ouverts)
print(f"Nombre de ports ouverts : {nb_ports_ouverts}")
print(f"Durée du scan : {time_fin - time_debut:.2f} secondes")