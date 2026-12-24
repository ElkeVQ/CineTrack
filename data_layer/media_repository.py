# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 13:20:58 2026

@author: elkev
"""

from data_layer.database import maak_verbinding

def add_media(media):
    verbinding = maak_verbinding()
    cursor = verbinding.cursor()
    
    cursor.execute("""
        INSERT INTO media (titel, type, genre, releasejaar, status, rating)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        media.titel,
        media.type,
        media.genre,
        media.releasejaar,
        media.status,
        media.rating
    ))
    
    verbinding.commit()
    verbinding.close()
    
def get_all_media(type_media):
    verbinding = maak_verbinding()
    cursor = verbinding.cursor()

    cursor.execute("""
        SELECT * FROM media
        WHERE type = ?
    """, (type_media,))

    results = cursor.fetchall()

    verbinding.close()

    return results

def search_media(type_media, titel):
    verbinding = maak_verbinding()
    cursor = verbinding.cursor()
    
    cursor.execute("""
        SELECT * FROM media
        WHERE type = ? AND titel LIKE ?
    """, (type_media, "%" + titel + "%"))
    
    results = cursor.fetchall()
    
    verbinding.close()
    return results

def update_media(titel, type_media, kolom, waarde):
    verbinding = maak_verbinding()
    cursor = verbinding.cursor()
    
    toegestaande_kolommen = ["titel", "genre", "releasejaar", "status", "rating"]
    
    if kolom not in toegestaande_kolommen:
        verbinding.close()
        print("Ongeldige kolom!")
        return
    
    cursor.execute(f"""
        UPDATE media
        SET {kolom} = ?
        WHERE id = ? AND type = ?
    """, (waarde, titel, type_media))
    
    results = cursor.fetchall()
    
    if len(results) == 0:
        print("Movie or series not found.")
    elif len(results) > 1:
        print("Multiple movies or series have this title.")
    
    verbinding.commit()
    verbinding.close()
    