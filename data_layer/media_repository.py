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
        INSERT INTO media (title, type, genre, release_year, status, rating)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        media.title,
        media.type,
        media.genre,
        media.release_year,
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

def search_media(type_media, title):
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT * FROM media
        WHERE type = ? AND title LIKE ?
    """, (type_media, "%" + title + "%"))
    
    results = cursor.fetchall()
    
    connection.close()
    return results

def update_media(title, type_media, field, value):
    connection = make_connection()
    cursor = connection.cursor()
    
    allowed_fields = ["title", "genre", "release_year", "status", "rating"]
    
    if field not in allowed_fields:
        connection.close()
        print("Invalid column!")
        return
    
    cursor.execute("""
        SELECT id FROM media
        WHERE title = ? AND type = ?
    """, (title, type_media))
    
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
            SET {field} = ?
            WHERE id = ?
        """, (value, media_id))

        connection.commit()
        print("Media updated successfully!")
        
    connection.close()
    
def delete_media(title, type_media):
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
    SELECT id FROM media
    WHERE title = ? AND type = ?
    """, (title, type_media))
    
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
            SUM(CASE WHEN status = 'Watched' THEN 1 ELSE 0 END),
            AVG(rating)
        FROM media
        WHERE type = 'Movie'
    """)
    
    results = cursor.fetchone()
    connection.close()
    return results

def get_all_media_for_export():
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT id, title, type, genre, release_year, status, rating
        FROM media
        ORDER BY type, title
    """)
    
    results = cursor.fetchall()
    connection.close()
    return results