#!/usr/bin/env python3
"""Analyse pédagogique de journaux SSH pour repérer des échecs répétés."""
import argparse
import re
from collections import Counter
from pathlib import Path

IP_PATTERN = r"(?:\d{1,3}\.){3}\d{1,3}"
FAILED_PATTERNS = [
    re.compile(rf"Failed password for (?:invalid user )?\S+ from ({IP_PATTERN})"),
    re.compile(rf"authentication failure.*rhost=({IP_PATTERN})"),
]

def extract_failed_ip(line: str):
    for pattern in FAILED_PATTERNS:
        match = pattern.search(line)
        if match:
            return match.group(1)
    return None

def analyze(path: Path, threshold: int):
    counts = Counter()
    total_failed = 0
    for line in path.read_text(errors="replace").splitlines():
        ip = extract_failed_ip(line)
        if ip:
            counts[ip] += 1
            total_failed += 1

    print(f"Fichier analysé : {path}")
    print(f"Échecs de connexion détectés : {total_failed}")
    print(f"Adresses IP distinctes : {len(counts)}")
    print(f"\nAdresses avec au moins {threshold} échecs :")
    suspicious = [(ip, count) for ip, count in counts.most_common() if count >= threshold]
    if not suspicious:
        print("Aucune adresse ne dépasse ce seuil.")
    for ip, count in suspicious:
        print(f"  {ip:<18} {count} échecs")

def main():
    parser = argparse.ArgumentParser(description="Repère les échecs SSH répétés dans un fichier de logs.")
    parser.add_argument("logfile", type=Path, help="Chemin du fichier de logs")
    parser.add_argument("--threshold", type=int, default=5, help="Seuil d'alerte (défaut : 5)")
    args = parser.parse_args()
    if args.threshold < 1:
        parser.error("--threshold doit être supérieur ou égal à 1")
    if not args.logfile.is_file():
        parser.error(f"Fichier introuvable : {args.logfile}")
    analyze(args.logfile, args.threshold)

if __name__ == "__main__":
    main()
