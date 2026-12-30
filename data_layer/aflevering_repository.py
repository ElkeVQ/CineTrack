# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 17:02:06 2026

@author: elkev
"""

from data_layer.database import make_connection

def get_series():
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT id, titel FROM media
        WHERE type = 'Serie'
        ORDER BY titel
    """)
    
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

    if cursor.rowcount == 0:
        print("Episode not found.")
    else:
        connection.commit()
        print("Episode status updated successfully!")

    connection.close()
    
def get_series_statistics():
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT COUNT(*)
        FROM media
        WHERE type = 'Serie'
    """)
    
    total_series = cursor.fetchone()[0]
    
    cursor.execute("""
        SELECT COUNT(*)
        FROM afleveringen
        WHERE bekeken = 1
    """)
    
    watched_episodes = cursor.fetchone()[0]
    
    cursor.execute("""
        SELECT COUNT(*)
        FROM afleveringen
    """)

    total_episodes = cursor.fetchone()[0]
    
    cursor.execute("""
        SELECT
            media.id,
            COUNT(afleveringen.id),
            SUM(CASE WHEN afleveringen.bekeken = 1 THEN 1 ELSE 0 END)
        FROM media
        LEFT JOIN afleveringen ON media.id = afleveringen.media_id
        WHERE media.type = 'Serie'
        GROUP BY media.id
    """)

    results = cursor.fetchall()

    connection.close()
    
    completed_series = 0
    total_progress = 0 
    series_with_episodes = 0

    for series in results:
        total_episodes = series[1]
        watched = series[2]

        if total_episodes > 0:
            series_with_episodes += 1

            progress = (watched / total_episodes) * 100
            total_progress += progress

            if watched == total_episodes:
                completed_series += 1

    if series_with_episodes > 0:
        average_progress = total_progress / series_with_episodes
    else:
        average_progress = 0

    return total_series, completed_series, watched_episodes, total_episodes, average_progress