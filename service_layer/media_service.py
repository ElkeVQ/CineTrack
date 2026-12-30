# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 13:53:16 2026

@author: elkev
"""

from domain_layer.media import Media
from data_layer import media_repository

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