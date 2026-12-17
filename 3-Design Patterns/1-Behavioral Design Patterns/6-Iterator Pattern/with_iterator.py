from typing import List
from abc import ABC, abstractmethod

class Song:
    def __init__(self, title):
        self.__title: str = title

    def get_title(self):
        return self.__title

class Iterator:
    @abstractmethod
    def has_next(self) -> bool:
        pass

    @abstractmethod
    def next(self):
        pass

class PlaylistIterator(Iterator):
    def __init__(self, song_list:List[Song]):
        self.__song_list = song_list
        self.__position = 0

    def has_next(self):
        if self.__position < len(self.__song_list):
            return True
        return False

    def next(self):
        while self.has_next() == True:
            song = self.__song_list[self.__position]
            self.__position += 1
            return song
        return None

class Playlist:
    def __init__(self):
        self.__playlist: List[Song] = []

    def add_song(self, song:Song):
        self.__playlist.append(song)

    def create_iterator(self) ->PlaylistIterator:
        return PlaylistIterator(self.__playlist)

playlsit = Playlist()
playlsit.add_song(Song("Song1"))
playlsit.add_song(Song("Song2"))
playlsit.add_song(Song("Song3"))
playlsit.add_song(Song("Song4"))

iterator = playlsit.create_iterator()
while iterator.has_next():
    print(iterator.next().get_title())
    