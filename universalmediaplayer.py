#duck typing implementation in python
class Song:
    def play(self):
        print("song is playing")

class Podcast:
    def play(self):
        print("podcast is playing")

class Audiobook:
    def play(self):
        print("audiobook is playing")

def playe(music):
    music.play()  


s = Song()
p = Podcast()
a = Audiobook()

playe(s)
playe(p)
playe(a)
