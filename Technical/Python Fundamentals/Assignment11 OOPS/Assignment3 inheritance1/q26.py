'''
26. Media Player

Abstract:

MediaPlayer

Derived:

AudioPlayer
VideoPlayer

Implement play functionality.
'''
from abc import ABC, abstractmethod
class MediaPlayer(ABC):
  @abstractmethod
  def play(self):
    pass

class AudioPlayer(MediaPlayer):
  def play(self):
    print("audio play")

class VideoPlayer(MediaPlayer):
  def play(self):
    print("video play")


ap = AudioPlayer()
vp = VideoPlayer()

ap.play()
vp.play()