# -*- coding: utf-8 -*-

from data_layer.database import make_database
from ui_layer.cli import start_menu

def main():
    make_database()
    print("Cinetrack database is ready.")
    start_menu()
    
if __name__ == "__main__":
    main()