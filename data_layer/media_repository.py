# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 13:20:58 2026

@author: elkev
"""

from data_layer.database import make_connection

def add_media(media):
    verbinding = make_connection()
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
    verbinding = make_connection()
    cursor = verbinding.cursor()

    cursor.execute("""
        SELECT * FROM media
        WHERE type = ?
    """, (type_media,))

    results = cursor.fetchall()

    verbinding.close()

    return results

def search_media(type_media, titel):
    verbinding = make_connection()
    cursor = verbinding.cursor()
    
    cursor.execute("""
        SELECT * FROM media
        WHERE type = ? AND titel LIKE ?
    """, (type_media, "%" + titel + "%"))
    
    results = cursor.fetchall()
    
    verbinding.close()
    return results

def update_media(titel, type_media, kolom, waarde):
    verbinding = make_connection()
    cursor = verbinding.cursor()
    
    toegestaande_kolommen = ["titel", "genre", "releasejaar", "status", "rating"]
    
    if kolom not in toegestaande_kolommen:
        verbinding.close()
        print("Invalid column!")
        return
    
    cursor.execute("""
        SELECT id FROM media
        WHERE titel = ? AND type = ?
    """, (titel, type_media))
    
    results = cursor.fetchall()
    
    if len(results) == 0:
        print("Movie or series not found.")
    elif len(results) > 1:
        print("Multiple movies or series have this title.")
        print("Please select a more specific record.")
    else:
        media_id = results[0][0]

        cursor.execute(f"""
            UPDATE media
            SET {kolom} = ?
            WHERE id = ?
        """, (waarde, media_id))

        verbinding.commit()
        print("Media updated successfully!")
        
    verbinding.close()
    
def delete_media(titel, type_media):
    verbinding = make_connection()
    cursor = verbinding.cursor()
    
    cursor.execute("""
    SELECT id FROM media
    WHERE titel = ? AND type = ?
    """, (titel, type_media))
    
    results = cursor.fetchall()
    
    if len(results) == 0:
        print("Movie or series not found.")
    elif len(results) > 1:
        print("Multiple movies or series have this title.")
        print("Please select a more specific record.")
    else:
        media_id = results[0][0]
        
        cursor.execute("""
        DELETE FROM media
        WHERE id = ?
        """, (media_id,))

        verbinding.commit()
        print("Media deleted successfully!")
        
    verbinding.close()
        
    