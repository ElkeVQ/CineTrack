# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 14:02:03 2026

@author: elkev
"""

def show_menu():
    print("\n===== CINETRACK =====")
    print("1. Manage media")
    print("2. Episode tracker")
    print("3. Statistics")
    print("4. Export to CSV")
    print("0. Exit")
    
def start_menu():
    while True:
        show_menu()
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            print("Media management")
        elif choice == "2":
            print("Episode tracker")
        elif choice == "3":
            print("Statistics")
        elif choice == "4":
            print("Export to CSV")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")