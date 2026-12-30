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
        SELECT id, title FROM media
        WHERE type = 'Series'
        ORDER BY title
    """)
    
    results = cursor.fetchall()
    connection.close()
    return results

def add_season(title, season, episode_count):
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT id FROM media
        WHERE title = ? and type = 'Series'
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
        SELECT COUNT(*) FROM episodes
        WHERE media_id = ? AND season = ?
    """, (media_id, season))
    
    amount = cursor.fetchone()[0]
    
    if amount > 0:
        print("This season already exists.")
        connection.close()
        return

    for number in range(1, episode_count + 1):
        cursor.execute("""
            INSERT INTO episodes
            (media_id, season, episode, watched)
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
        SELECT episodes.season,
               episodes.episode,
               episodes.watched
        FROM episodes
        JOIN media ON episodes.media_id = media.id
        WHERE media.title = ? AND media.type = 'Series'
        ORDER BY episodes.season, episodes.episode
    """, (title,))
    
    results = cursor.fetchall()
    connection.close()
    return results

def update_episode_status(title, season, episode, watched):
    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id FROM media
        WHERE title = ? AND type = 'Series'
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
        UPDATE episodes
        SET watched = ?
        WHERE media_id = ? AND season = ? AND episode = ?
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
        WHERE type = 'Series'
    """)
    
    total_series = cursor.fetchone()[0]
    
    cursor.execute("""
        SELECT COUNT(*)
        FROM episodes
        WHERE watched = 1
    """)
    
    watched_episodes = cursor.fetchone()[0]
    
    cursor.execute("""
        SELECT COUNT(*)
        FROM episodes
    """)

    total_episodes = cursor.fetchone()[0]
    
    cursor.execute("""
        SELECT
            media.id,
            COUNT(episodes.id),
            SUM(CASE WHEN episodes.watched = 1 THEN 1 ELSE 0 END)
        FROM media
        LEFT JOIN episodes ON media.id = episodes.media_id
        WHERE media.type = 'Series'
        GROUP BY media.id
    """)

    results = cursor.fetchall()

    connection.close()
    
    completed_series = 0
    total_progress = 0 
    series_with_episodes = 0

    for series in results:
        series_total = series[1]
        series_watched = series[2]

        if series_total > 0:
            series_with_episodes += 1

            progress = (series_watched / series_total) * 100
            total_progress += progress

            if series_watched == series_total:
                completed_series += 1

    if series_with_episodes > 0:
        average_progress = total_progress / series_with_episodes
    else:
        average_progress = 0

    total_episodes = sum(series[1] for series in results)

    return total_series, completed_series, watched_episodes, total_episodes, average_progress

def get_all_episodes_for_export():
    connection = make_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
        SELECT
            media.title,
            episodes.season,
            episodes.episode,
            episodes.watched
        FROM episodes
        JOIN media ON episodes.media_id = media.id
        WHERE media.type = 'Series'
        ORDER BY media.title, episodes.season, episodes.episode
    """)
    
    results = cursor.fetchall()
    connection.close()
    
    return results