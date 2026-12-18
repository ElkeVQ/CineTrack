# -*- coding: utf-8 -*-

#importing modules
import sqlite3
import json
from pathlib import Path

def maak_verbinding():
    projectmap = Path(__file__).resolve().parent.parent
    config_bestand = projectmap / "config.json"

    with open(config_bestand, "r", encoding="utf-8") as bestand:
        instellingen = json.load(bestand)

    database_pad = projectmap / instellingen["database_path"]
    database_pad.parent.mkdir(parents=True, exist_ok=True)

    verbinding = sqlite3.connect(database_pad)
    verbinding.execute("PRAGMA foreign_keys = ON")

    return verbinding

def maak_tabellen():
    verbinding = maak_verbinding()
    cursor = verbinding.cursor()
    
    #tabel media
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS media (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titel TEXT NOT NULL,
            type TEXT NOT NULL
                CHECK(type IN ('Film', 'Serie')),
            genre TEXT,
            releasejaar INTEGER,
            status TEXT NOT NULL DEFAULT 'Nog te bekijken'
                CHECK(status IN ('Nog te bekijken', 'Bezig', 'Bekeken')),
            rating INTEGER CHECK(rating BETWEEN 1 AND 10)
        )
    """)
    
    #tabel afleveringen
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS afleveringen (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        media_id INTEGER NOT NULL,
        seizoen INTEGER NOT NULL CHECK(seizoen > 0),
        aflevering INTEGER NOT NULL CHECK(aflevering > 0),
        bekeken INTEGER NOT NULL DEFAULT 0
            CHECK(bekeken IN (0, 1)),

        FOREIGN KEY (media_id) REFERENCES media(id)
            ON DELETE CASCADE,

        UNIQUE(media_id, seizoen, aflevering)
    )
""")
    
    verbinding.commit()
    verbinding.close()