# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 13:53:16 2026

@author: elkev
"""

from domain.media import Media
from data_layer import media_repository

def check_type(type_media):
    if type_media not in ["Film", "Serie"]:
       raise ValueError("Type must be Film or Serie.")
       
def check_rating(rating):
    if rating is not None:
        if rating < 1 or rating > 10:
            raise ValueError("Rating must be between 1 and 10.")