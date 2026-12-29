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