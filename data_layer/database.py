# -*- coding: utf-8 -*-

#importing modules
import sqlite3
import json
from pathlib import Path

def make_connection():
    projectmap = Path(__file__).resolve().parent.parent
    config_bestand = projectmap / "config.json"
    if not config_bestand.exists():
      config_bestand = projectmap / "config.example.json"

    with open(config_bestand, "r", encoding="utf-8") as bestand:
        instellingen = json.load(bestand)

    database_pad = projectmap / instellingen["database_path"]
    database_pad.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(database_pad)
    connection.execute("PRAGMA foreign_keys = ON")

    return connection

def make_database():
    connection = make_connection()
    cursor = connection.cursor()
    
    #tabel media
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS media (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            type TEXT NOT NULL
                CHECK(type IN ('Movie', 'Series')),
            genre TEXT,
            release_year INTEGER,
            status TEXT NOT NULL DEFAULT 'Plan to watch'
                CHECK(status IN ('Plan to watch', 'Watching', 'Watched')),
            rating INTEGER CHECK(rating BETWEEN 1 AND 10)
            )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS episodes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            media_id INTEGER NOT NULL,
            season INTEGER NOT NULL CHECK(season > 0),
            episode INTEGER NOT NULL CHECK(episode > 0),
            watched INTEGER NOT NULL DEFAULT 0
                CHECK(watched IN (0, 1)),

            FOREIGN KEY (media_id) REFERENCES media(id)
                ON DELETE CASCADE,

            UNIQUE(media_id, season, episode)
            )
    """)
    
    connection.commit()
    connection.close()