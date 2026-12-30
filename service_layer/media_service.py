# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 13:53:16 2026

@author: elkev
"""

from domain_layer.media import Media
from data_layer import media_repository

def check_type(type_media):
    if type_media not in ["Film", "Serie"]:
       raise ValueError("Type must be Film or Serie.")
       
def check_rating(rating):
    if rating is not None:
        rating = int(rating)
        if rating < 1 or rating > 10:
            raise ValueError("Rating must be between 1 and 10.")
            
def add_media(titel, type_media, genre, releasejaar):
    check_type(type_media)
    media = Media(titel, type_media, genre, releasejaar)
    media_repository.add_media(media)
    
def get_all_media(type_media):
    check_type(type_media)
    return media_repository.get_all_media(type_media)

def search_media(type_media, titel):
    check_type(type_media)
    return media_repository.search_media(type_media, titel)

def update_media(titel, type_media, kolom, waarde):
    check_type(type_media)
    
    if kolom == "rating":
        check_rating(waarde)

    if kolom == "status":
        if waarde not in ["Nog te bekijken", "Bezig", "Bekeken"]:
            raise ValueError("Invalid status.")

    media_repository.update_media(titel, type_media, kolom, waarde)
    
def delete_media(titel, type_media):
    check_type(type_media)
    media_repository.delete_media(titel, type_media)
    
def get_movie_statistics():
    total, watched, average_rating = (media_repository.get_movie_statistics())

    if average_rating is None:
        average_rating = 0

    return total, watched, round(average_rating, 1)