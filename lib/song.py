class Song:
    #class attributes that can be accessed by all objects within the Song class
    count = 0
    genres = ["rnb", "afro_beats", "bongo", "pop", "Rock"]
    artists = ["Chris Brown", "Her", "Ella Mai", "Bryson Tiller", "Diamond", "Ruger", "Beyonce"]
    genre_count = {}
    artist_count = {}
    
    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre
        
        #calling the class methods
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)
        
    @classmethod    
    def add_song_to_count(cls):
        cls.count += 1
        
    @classmethod
    def add_to_genres(cls, genre_name):
        #add name of a genre only if it does not exist in genres to ensure no duplicates
        if genre_name not in cls.genres:
            cls.genres.append(genre_name)
        
    @classmethod
    def add_to_artists(cls, artist_name):
        #add name of an artist only if the name does not exist to ensure no duplicates
        if artist_name not in cls.artists:
            cls.artists.append(artist_name)
            
    @classmethod
    def add_to_genre_count(cls, genre):
        # check if the genre key already exists in the dictionary
        if genre in cls.genre_count:
            #update genre_count by 1
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1
            
    @classmethod
    def add_to_artists_count(cls, artist):
        #check if artist is in dictionary
        if artist in cls.artist_count:
            #update the number of artists by 1
            cls.artist_count[artist] += 1
        else:
            #add key and set to 1
            cls.artist_count[artist] = 1