class Media:
    def __init__(self, titel, type, genre, releasejaar, status="Nog te bekijken", rating=None):

        self.titel = titel
        self.type = type
        self.genre = genre
        self.releasejaar = releasejaar
        self.status = status
        self.rating = rating