class PlaylistManager:
    def __init__ (self):
        self.songs = []             # list of the file paths
        self.current_index = -1     # Konsa song play ho rha h

    def add_songs(self, path):      #jb class ke ander koi function(method) bnta h, wo class ke variable ko access krne k liye self ka use krta h (object ko refer krta h) or iss object k ander jo songs list h usko use kro 
        """Add one song to playlist"""  # path: parameter h jo function call krte time user pass krta h 
        self.songs.append(path)

        if self.current_index == -1:
            self.current_index = 0

    def add_multiple(self, song_list):
        """Add many songs at once"""
        self.songs.extend(song_list)

        # If list was empty before adding set index = 0
        if self.current_index == -1 and len(self.songs) > 0:
            self.current_index = 0

    def remove_song(self, index):
        """Remove song at index"""
        if 0 <= index < len(self.songs):
            self.songs.pop(index)

            # adjuct current index if needed
            if index <= self.current_index:
                self.current_index -= 1
            
            # Previous negetive index
            if self.current_index < 0 and len(self.songs) > 0:
                self.current_index = 0

    def get_current_song(self):
        """Return currently active song path"""
        if 0<= self.current_index < len(self.songs):
            return self.songs[self.current_index]
        return None
    
    def next_song(self):
        """Move to next song"""
        if len(self.songs) == 0:
            return None
        
        self.current_index = (self.current_index + 1) % len(self.songs)
        return self.get_current_song()
    
    def previous_song(self):
        """Move to previous song"""
        if len(self.songs) == 0:
            return None
        
        self.current_index = (self.current_index - 1) % len(self.songs)
        return self.get_current_song()
    
    def set_current_index(self, index):
        """Manually set current playing index"""
        if 0<= index < len(self.songs):
            self.current_index = index
        