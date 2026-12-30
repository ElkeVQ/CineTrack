class Media:
    def __init__(self, title, type, genre, release_year, status="Plan to watch", rating=None):

        self.title = title
        self.type = type
        self.genre = genre
        self.release_year = release_year
        self.status = status
        self.rating = rating