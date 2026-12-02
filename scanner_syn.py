import ipaddress
import time
from sys import argv
from concurrent.futures import ThreadPoolExecutor
from scapy.all import IP, TCP, sr1


# --- 1. Choix de la cible -------------------------------------------------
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


# --- 2. Tester un seul port avec un SYN -----------------------------------
def scan_port(cible, port):
    paquet = IP(dst=cible) / TCP(dport=port, flags="S")
    reponse = sr1(paquet, timeout=1, verbose=0)

    if reponse is None:
        return "filtré"
    elif reponse[TCP].flags == "SA":
        return "ouvert"
    elif "R" in reponse[TCP].flags:
        return "fermé"


# --- 3. Scanner tous les ports en parallèle -------------------------------
ports = range(1, 1025)

time_debut = time.perf_counter()

with ThreadPoolExecutor(max_workers=50) as executor:
    etats = list(executor.map(lambda port: scan_port(cible, port), ports))

time_fin = time.perf_counter()


# --- 4. Afficher le résultat ----------------------------------------------
ports_ouverts = [port for port, etat in zip(ports, etats) if etat == "ouvert"]
nb_filtres = etats.count("filtré")

print("Ports ouverts :", ports_ouverts)
print(f"Nombre de ports ouverts : {len(ports_ouverts)}")
print(f"Nombre de ports filtrés : {nb_filtres}")
print(f"Durée du scan : {time_fin - time_debut:.2f} secondes")
