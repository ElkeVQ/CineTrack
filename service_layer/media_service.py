# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 13:53:16 2026

@author: elkev
"""

from domain_layer.media import Media
from data_layer import media_repository
from data_layer import episode_repository
import os
import csv

def check_type(type_media):
    if type_media not in ["Movie", "Series"]:
       raise ValueError("Type must be Movie or Series.")
       
def check_rating(rating):
    if rating is not None:
        rating = int(rating)
        if rating < 1 or rating > 10:
            raise ValueError("Rating must be between 1 and 10.")
            
def add_media(title, type_media, genre, release_year):
    check_type(type_media)
    media = Media(title, type_media, genre, release_year)
    media_repository.add_media(media)
    
def get_all_media(type_media):
    check_type(type_media)
    return media_repository.get_all_media(type_media)

def search_media(type_media, title):
    check_type(type_media)
    return media_repository.search_media(type_media, title)

def update_media(title, type_media, field, value):
    check_type(type_media)
    
    if field == "rating":
        check_rating(value)

    if field == "status":
        if value not in ["Plan to watch", "Watching", "Watched"]:
            raise ValueError("Invalid status.")

    media_repository.update_media(title, type_media, field, value)
    
def delete_media(title, type_media):
    check_type(type_media)
    media_repository.delete_media(title, type_media)
    
def get_movie_statistics():
    total, watched, average_rating = (media_repository.get_movie_statistics())

    if average_rating is None:
        average_rating = 0

    return total, watched, round(average_rating, 1)

def export_to_csv(export_type):
    project_folder = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    export_folder = os.path.join(project_folder, "exports")

    os.makedirs(export_folder, exist_ok=True)

    if export_type == "movies":
        data = media_repository.get_all_media("Movie")

        headers = [
            "ID", "Title", "Type", "Genre",
            "Release Year", "Status", "Rating"
        ]

        filename = "movies.csv"

    elif export_type == "series":
        data = media_repository.get_all_media("Series")

        headers = [
            "ID", "Title", "Type", "Genre",
            "Release Year", "Status", "Rating"
        ]

        filename = "series.csv"

    elif export_type == "episodes":
        data = episode_repository.get_all_episodes_for_export()

        headers = [
            "Series", "Season", "Episode", "Watched"
        ]

        filename = "episodes.csv"

    elif export_type == "all":
        data = media_repository.get_all_media_for_export()

        headers = [
            "ID", "Title", "Type", "Genre",
            "Release Year", "Status", "Rating"
        ]

        filename = "full_collection.csv"

    else:
        raise ValueError("Invalid export type.")

    file_path = os.path.join(export_folder, filename)

    with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file, delimiter=";")

        writer.writerow(headers)
        writer.writerows(data)

    return file_path