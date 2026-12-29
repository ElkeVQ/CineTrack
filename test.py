# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 17:38:01 2026

@author: elkev
"""

from service_layer import aflevering_service

aflevering_service.update_episode_status(
    "Breaking Bad", 1, 3, True
)

episodes = aflevering_service.get_episodes("Breaking Bad")

for episode in episodes:
    print(episode)
    
aflevering_service.update_episode_status(
    "Breaking Bad", 1, 3, False
)