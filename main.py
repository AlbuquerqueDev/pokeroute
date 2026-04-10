# @Author: Pedro Albuquerque

import requests
import sys


def main():

    if len(sys.argv) != 3:
        print("USO: python3 main.py [REGIÃO] [ROTA]")
        print("Exemplo: python3 main.py kalos rota1")
        exit(1)

    regiao = sys.argv[1].lower()
    rota = sys.argv[2].lower()

    local = f"{regiao}-{rota}-area"

    # todo: realizar busca sequencial (região / rota / area)

    url = "https://pokeapi.co/api/v2/location-area/"

    try:
        r = requests.get(url, timeout=10)

        if r.status_code == 404:
            print(f"O local {local} não foi encontrado.")
            return

        r.raise_for_status()

    except requests.exceptions.Timeout:
        print("ERRO: Requisição expirada.")
        exit(1)


if __name__ == "__main__":
    main()
