# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 14:02:03 2026

@author: elkev
"""
from service_layer import media_service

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
            manage_media()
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
            
def manage_media():
    while True:
        print("\n===== MANAGE MEDIA =====")
        print("1. Add movie or series")
        print("2. View all media")
        print("3. Search media")
        print("4. Update media")
        print("5. Delete media")
        print("6. Change status")
        print("7. Rate media")
        print("0. Back")
        
        choice = input("Enter your choice: ")
        

        try:
            if choice == "1":
                titel = input("Title: ")
                type_media = input("Type (Film/Serie): ")
                genre = input("Genre: ")
                releasejaar = input("Release year: ")

                media_service.add_media(
                    titel, type_media, genre, releasejaar
                )

                print("Media added successfully!")

            elif choice == "2":
                type_media = input("Type (Film/Serie): ")

                resultaten = media_service.get_all_media(type_media)

                for media in resultaten:
                    print(media)

            elif choice == "3":
                type_media = input("Type (Film/Serie): ")
                titel = input("Search title: ")

                resultaten = media_service.search_media(
                    type_media, titel
                )

                for media in resultaten:
                    print(media)

            elif choice == "4":
                titel = input("Title: ")
                type_media = input("Type (Film/Serie): ")
                kolom = input(
                    "Field (titel/genre/releasejaar/status/rating): "
                )
                waarde = input("New value: ")

                media_service.update_media(
                    titel, type_media, kolom, waarde
                )

            elif choice == "5":
                titel = input("Title: ")
                type_media = input("Type (Film/Serie): ")

                bevestiging = input(
                    "Are you sure you want to delete this media? (yes/no): "
                )

                if bevestiging.lower() == "yes":
                    media_service.delete_media(titel, type_media)

            elif choice == "6":
                titel = input("Title: ")
                type_media = input("Type (Film/Serie): ")

                print("1. Nog te bekijken")
                print("2. Bezig")
                print("3. Bekeken")

                status_keuze = input("Choose status: ")

                if status_keuze == "1":
                    status = "Nog te bekijken"
                elif status_keuze == "2":
                    status = "Bezig"
                elif status_keuze == "3":
                    status = "Bekeken"
                else:
                    print("Invalid status!")
                    continue

                media_service.update_media(
                    titel, type_media, "status", status
                )

            elif choice == "7":
                titel = input("Title: ")
                type_media = input("Type (Film/Serie): ")
                rating = input("Rating (1-10): ")

                media_service.update_media(
                    titel, type_media, "rating", rating
                )

            elif choice == "0":
                break

            else:
                print("Invalid choice!")

        except ValueError as fout:
            print("Error:", fout)
            
        
        
        
        
        
        