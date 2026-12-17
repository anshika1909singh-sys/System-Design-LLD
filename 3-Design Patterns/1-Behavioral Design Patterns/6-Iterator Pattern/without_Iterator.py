from typing import List

class Song:
    def __init__(self, title):
        self.__title: str = title

    def get_title(self):
        return self.__title

class Playlist:
    def __init__(self):
        self.__playlist: List[Song] = []

    def add_song(self, song :Song):
        self.__playlist.append(song)

    def get_playlist(self):
        return self.__playlist

playlist = Playlist()
playlist.add_song(Song("song1"))
playlist.add_song(Song("song2"))
playlist.add_song(Song("song3"))
playlist.add_song(Song("song4"))

for i in range(len(playlist.get_playlist())):
    print(playlist.get_playlist()[i].get_title())

# Now if we want to use set instead of list, it won't iterate because set does not have indexes.