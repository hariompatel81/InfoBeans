'''
15. Write a Java program to create a class called "MusicLibrary" with a collection of songs and methods to add and remove songs, and to play a random song.
'''
import random
class MusicLibrary:
  def __init__(self):
    self.songs = []

  def add_song(self, song):
    if song not in self.songs:
      self.songs.append(song)
      print("Song added successfully!!!")
    else :
      print("Song already exist!!!")

  def remove_song(self, song):
      if song in self.songs:
        self.songs.remove(song)
        print("Element removed successfully!!!")
      else :
        print("Element not found!!!")

  def random_song(self):
    if not self.songs:
      print("Lybrary is empty!!!")
      return
    
    random_song = random.choice(self.songs)
    print(f"Random song : {random_song}") 

m1 = MusicLibrary()
m1.add_song("s1")
m1.add_song("s2")
m1.add_song("s3")
m1.add_song("s4")

m1.remove_song("s5")
m1.remove_song("s4")

m1.random_song()