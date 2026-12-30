# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 18:00:39 2026

@author: elkev
"""

class Episode: 
    def __init__(self, media_id, season, episode, watched=False):
        self.media_id = media_id
        self.season = season
        self.episode = episode
        self.watched = watched