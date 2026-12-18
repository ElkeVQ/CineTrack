# -*- coding: utf-8 -*-

from data_layer.database import maak_tabellen

def main():
    maak_tabellen()
    print("Cinetrack database is ready.")
    
if __name__ == "__main__":
    main()