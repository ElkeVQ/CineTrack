# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 13:20:58 2026

@author: elkev
"""

from data_layer.database import make_connection

def add_media(media):
    connection = make_connection()
    cursor = connection.cursor()
    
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
    
    connection.commit()
    connection.close()
    
def get_all_media(type_media):
    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM media
        WHERE type = ?
    """, (type_media,))

    results = cursor.fetchall()

    connection.close()

    return results

def search_media(type_media, titel):
    verbinding = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT * FROM media
        WHERE type = ? AND titel LIKE ?
    """, (type_media, "%" + titel + "%"))
    
    results = cursor.fetchall()
    
    connection.close()
    return results

def update_media(titel, type_media, kolom, waarde):
    connection = make_connection()
    cursor = connection.cursor()
    
    toegestaande_kolommen = ["titel", "genre", "releasejaar", "status", "rating"]
    
    if kolom not in toegestaande_kolommen:
        connection.close()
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

        connection.commit()
        print("Media updated successfully!")
        
    connection.close()
    
def delete_media(titel, type_media):
    connection = make_connection()
    cursor = connection.cursor()
    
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

        connection.commit()
        print("Media deleted successfully!")
        
    connection.close()
        
def get_movie_statistics():
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(CASE WHEN status = 'Bekeken' THEN 1 ELSE 0 END),
            AVG(rating)
        FROM media
        WHERE type = 'Film'
    """)
    
    results = cursor.fetchone()
    connection.close()
    return results
    
    
    