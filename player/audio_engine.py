import os
import pygame
from mutagen.mp3 import MP3

class AudioPlayer:
    def __init__(self):
        pygame.mixer.init()
        self.current_song = None
        self.paused = False
        self.start_time = 0             # time when play started
        self.pause_time = 0             # offset saved while paused
        
    def load(self, path):
        if not os.path.exists(path):
            raise FileNotFoundError("Song file does not exist: " + path)
        
        self.current_song = path
        pygame.mixer.music.load(path)
        self.start_time = 0
        self.pause_time = 0

    def play(self):
        pygame.mixer.music.play()
        self.paused = False
        self.start_time = (pygame.time.get_ticks()/1000) - self.start_time

    def pause(self):
        if not self.paused:
            pygame.mixer.music.pause()
            self.paused = True
            self.pause_time = (pygame.time.get_ticks() / 1000) - self.pause_time

    def resume(self):
        if self.paused:
            pygame.mixer.music.unpause()
            self.paused = False
            self.start_time = (pygame.time.get_ticks() / 1000) - self.pause_time

    def stop(self):
        pygame.mixer.music.stop()
        self.start_time = 0
        self.pause_time = 0
        self.paused = False

    def set_volume(self, value):
        pygame.mixer.music.set_volume(float(value))         # volume 0 to 1

    def get_length(self):                                   # Song total duration
        if not self.current_song:
            return 0
        audio = MP3(self.current_song)
        return audio.info.length                            #seconds
    
    def get_pos(self):   
        """ Return accurate playback time in seconds."""                                   # song currently kitta play ho chuka h 
        if not self.current_song:     
            return 0
        
        now = pygame.time.get_ticks() / 1000

        if self.paused:
            return self.pause_time
        
        return now - self.start_time
    
    def seek(self, position):
        """Seek without breaking playback timer."""
        if self.current_song:
            pygame.mixer.music.play(start=float(position))
            self.paused = False
            self.start_time = (pygame.time.get_ticks() / 1000) - position