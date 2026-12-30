# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 14:02:03 2026

@author: elkev
"""
from service_layer import media_service
from service_layer import episode_service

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
            episode_tracker()
        elif choice == "3":
            show_statistics()
        elif choice == "4":
            export_menu()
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
                title = input("Title: ")
                type_media = input("Type (Movie/Series): ")
                genre = input("Genre: ")
                release_year = input("Release year: ")

                media_service.add_media(title, type_media, genre, release_year)

                print("Media added successfully!")

            elif choice == "2":
                type_media = input("Type (Movie/Series): ")

                results = media_service.get_all_media(type_media)
                
                if not results:
                    print("No media found.")
                else:
                    for media in results:
                        print(media)

            elif choice == "3":
                type_media = input("Type (Movie/Series): ")
                title = input("Search title: ")

                results = media_service.search_media(type_media, title)

                if not results:
                    print("No media found.")
                else:
                    for media in results:
                        print(media)

            elif choice == "4":
                title = input("Title: ")
                type_media = input("Type (Movie/Series): ")
                field = input("Field (title/genre/release_year/status/rating): ")
                value = input("New value: ")

                media_service.update_media(title, type_media, field, value)

            elif choice == "5":
                title = input("Title: ")
                type_media = input("Type (Movie/Series): ")

                confirmation = input("Are you sure you want to delete this media? (yes/no): ")

                if confirmation.lower() == "yes":
                    media_service.delete_media(title, type_media)

            elif choice == "6":
                title = input("Title: ")
                type_media = input("Type (Movie/Series): ")

                print("1. Plan to watch")
                print("2. Watching")
                print("3. Watched")

                status_choice = input("Choose status: ")

                if status_choice == "1":
                    status = "Plan to watch"
                elif status_choice == "2":
                    status = "Watching"
                elif status_choice == "3":
                    status = "Watched"
                else:
                    print("Invalid status!")
                    continue

                media_service.update_media(title, type_media, "status", status)

            elif choice == "7":
                title = input("Title: ")
                type_media = input("Type (Movie/Series): ")
                rating = input("Rating (1-10): ")

                media_service.update_media(title, type_media, "rating", rating)

            elif choice == "0":
                break

            else:
                print("Invalid choice!")

        except ValueError as error:
            print("Error:", error)
            
def episode_tracker():
    series = episode_service.get_series()

    if not series:
        print("No series found.")
        return

    print("\n===== SELECT SERIES =====")

    for number, serie in enumerate(series, start=1):
        print(f"{number}. {serie[1]}")

    while True:
        choice = input("Select a series (0 to cancel): ")

        if choice == "0":
            return

        if not choice.isdigit():
            print("Invalid choice.")
            continue

        choice = int(choice)

        if 1 <= choice <= len(series):
            selected_series = series[choice - 1]
            title = selected_series[1]
            break

        print("Invalid choice.")

    while True:
        print(f"\n===== {title.upper()} =====")
        print("1. Add season")
        print("2. View episodes")
        print("3. Mark episode as watched")
        print("4. Mark episode as unwatched")
        print("5. View progress")
        print("0. Back")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                season = input("Season number: ")
                episode_count = input("Number of episodes: ")

                episode_service.add_season(title, season, episode_count)

            elif choice == "2":
                episodes = episode_service.get_episodes(title)

                if not episodes:
                    print("No episodes found.")

                else:
                    current_season = None

                    for episode in episodes:
                        season, number, watched = episode

                        if season != current_season:
                            print(f"\nSeason {season}")
                            current_season = season

                        status = "Watched" if watched == 1 else "Not watched"

                        print(f"Episode {number}: {status}")

            elif choice == "3" or choice == "4":
                season = input("Season number: ")
                episode = input("Episode number: ")

                watched = choice == "3"

                episode_service.update_episode_status(title, season, episode, watched)
                
            elif choice == "5":
                watched, total, progress, next_episode = (episode_service.get_progress(title))

                print(f"\nWatched: {watched}/{total}")
                print(f"Progress: {progress:.1f}%")

                if next_episode is not None:
                    print(
                        f"Next episode: "
                        f"S{next_episode[0]:02d}E{next_episode[1]:02d}"
                    )
                elif total > 0:
                    print("All registered episodes watched!")
                else:
                    print("No episodes registered.")

            elif choice == "0":
                break

            else:
                print("Invalid choice.")

        except ValueError as error:
            print("Error:", error)
            
def show_statistics():
    total_movies, watched_movies, average_rating = (media_service.get_movie_statistics())
    total_series, completed_series, watched_episodes, total_episodes, average_progress = (episode_service.get_series_statistics())
        
    print("\n===== CINETRACK STATISTICS =====")
        
    print("\nMovies")
    print("-"*30)
    print(f"Total movies: {total_movies}")
    print(f"Watched movies: {watched_movies}")
    print(f"Average rating: {average_rating}/10")
        
    print("\nSeries")
    print("-"*30)
    print(f"Total series: {total_series}")
    print(f"Completed series: {completed_series}")
    print(f"Watched episodes: {watched_episodes}")
    print(f"Total episodes: {total_episodes}")
    print(f"Average progress: {average_progress}%")
              
def export_menu():
    while True:
        print("\n===== EXPORT TO CSV =====")
        print("1. Export movies")
        print("2. Export series")
        print("3. Export episodes")
        print("4. Export full collection")
        print("0. Back")
        
        choice = input("Enter your choice: ")
        
        if choice == "0":
            break
        
        export_options = {
            "1": "movies",
            "2": "series",
            "3": "episodes",
            "4": "all"
        }

        if choice in export_options:
            try:
                file_path = media_service.export_to_csv(export_options[choice])

                print("CSV exported successfully!")
                print("File location:", file_path)

            except (ValueError, OSError) as error:
                print("Error:", error)

        else:
            print("Invalid choice!")
        
        
        
        
        
        