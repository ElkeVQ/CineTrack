# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 17:02:06 2026

@author: elkev
"""

from data_layer.database import make_connection

def get_series(title):
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT id, titel FROM media
        WHERE type = 'Serie' AND titel = ?
    """, (title,))
    
    results = cursor.fetchall()
    connection.close()
    return results

def add_season(title, season, episode_count):
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT id FROM media
        WHERE titel = ? and type = 'Serie'
    """, (title,))
    
    results = cursor.fetchall()
    
    if len(results) == 0:
        print("Series not found.")
        connection.close()
        return

    elif len(results) > 1:
        print("Multiple series have this title.")
        connection.close()
        return
    
    media_id = results[0][0]
    
    cursor.execute("""
        SELECT COUNT(*) FROM afleveringen
        WHERE media_id = ? AND seizoen = ?
    """, (media_id, season))
    
    amount = cursor.fetchone()[0]
    
    if amount > 0:
        print("This season already exists.")
        connection.close()
        return

    for number in range(1, episode_count + 1):
        cursor.execute("""
            INSERT INTO afleveringen
            (media_id, seizoen, aflevering, bekeken)
            VALUES (?, ?, ?, 0)
        """, (media_id, season, number))
        
    connection.commit()
    connection.close()

    print("Season added successfully!")
    print(f"{episode_count} episodes created.")
    
def get_episodes(title):
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT afleveringen.seizoen,
               afleveringen.aflevering,
               afleveringen.bekeken
        FROM afleveringen
        JOIN media ON afleveringen.media_id = media.id
        WHERE media.titel = ? AND media.type = 'Serie'
        ORDER BY afleveringen.seizoen, afleveringen.aflevering
    """, (title,))
    
    results = cursor.fetchall()
    connection.close()
    return results

def update_episode_status(title, season, episode, watched):
    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id FROM media
        WHERE titel = ? AND type = 'Serie'
    """, (title,))

    results = cursor.fetchall()

    if len(results) == 0:
        print("Series not found.")
        connection.close()
        return

    elif len(results) > 1:
        print("Multiple series have this title.")
        connection.close()
        return

    media_id = results[0][0]

    cursor.execute("""
        UPDATE afleveringen
        SET bekeken = ?
        WHERE media_id = ? AND seizoen = ? AND aflevering = ?
    """, (int(watched), media_id, season, episode))

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        print("Episode not found.")
    else:
        connection.commit()
        print("Episode status updated successfully!")

    connection.close()
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    