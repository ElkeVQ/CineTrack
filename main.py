# -*- coding: utf-8 -*-

from data_layer.database import maak_tabellen
from ui_layer.cli import start_menu

def main():
    maak_tabellen()
    print("Cinetrack database is ready.")
    start_menu()
    
if __name__ == "__main__":
    main()