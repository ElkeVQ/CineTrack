# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 17:22:44 2026

@author: elkev
"""

from data_layer import aflevering_repository

def get_series():
    return aflevering_repository.get_series()

def add_season(title, season, episode_count):
    season = int(season)
    episode_count = int(episode_count)
    
    if season < 1:
        raise ValueError("Season number must be greater than 0.")
        
    if episode_count < 1:
        raise ValueError("Number of episodes must be greater tham 0.")
        
    aflevering_repository.add_season(title, season, episode_count)
    
def get_episodes(title):
    return aflevering_repository.get_episodes(title)

def update_episode_status(title, season, episode, watched):
    season = int(season)
    episode = int(episode)

    if season < 1:
        raise ValueError("Season number must be greater than 0.")

    if episode < 1:
        raise ValueError("Episode number must be greater than 0.")

    aflevering_repository.update_episode_status(title, season, episode, watched)