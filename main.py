from tkinter import Tk, filedialog
from player.ui_components import create_ui      #Design full Ui inside ui_components.py
from player.audio_engine import AudioPlayer
from player.playlist_manager import PlaylistManager
from player.metadata import extract_album_art
from PIL import ImageTk


def main():
    # Create the main window
    root = Tk()
    root.title("Melody Hub")
    root.geometry("600x500")
    root.configure(bg = "#1e1e1e")              #Dark theme background


    # Create audio + playlist system:
    audio = AudioPlayer()                          # Audio system create krega
    playlist = PlaylistManager()                    # Playlist system create krega


    # Call UI builder function
    ui = create_ui(root)                         #This calls our ui builder file / UI components load krega or function call kra h simply
    
    #SEEK FLAG
    user_dragging = {"value": False}            #Fix : dict use to avoid nonlocal issues        
    # Button Function Binding (Most important):- App functions behaviour logic
    def open_file():
        song = filedialog.askopenfilename(
            title = "Select MP3 File",               # User will select a song   
            filetypes = [("MP3 Files", "*.mp3")]
        )
         
        if song:
            playlist.add_songs(song)         #playlist m add kro
            audio.load(song)           #Audio system m load krega song
            update_album_art(song)
    def play_music():                            # Agr koi song selected h toh play krdo ni h toh open dialog show kro 
        song = playlist.get_current_song()
        if song:
            audio.load(song)
            audio.play()
            update_album_art(song)
        else:
            open_file()
                   

    def pause_music():
        audio.pause()                           # Backend handle krega paused/resume state 

    def stop_music():
        audio.stop()

    def next_song():                            #playlist m index change kr deta h and uss song ko play krdeta h 
        song = playlist.next_song()
        if song:
            audio.load(song)
            audio.play()
            update_album_art(song)

    def prev_song():
        song = playlist.previous_song(  )
        if song:
            audio.load(song)
            audio.play()
            update_album_art(song)

    def change_volume(val):
        audio.set_volume(float(val)/100)

    def seek_song(val):
        audio.seek(float(val))

    #Seek bar event handler
    def on_seek_start(event):
        user_dragging["value"] = True
    
    def on_seek_end(event):
        user_dragging["value"] = False
        value = ui["seek_bar"].get()
        audio.seek(float(value))

    # Auto update seek bar
    def update_seek():                          # iss s bar automatically chlti rhegi
        seek = ui["seek_bar"]
        
        if audio.current_song and not audio.paused:
            pos = audio.get_pos()
            length = audio.get_length()
            seek_bar.config(to=length)

            if not user_dragging["value"]:                  # update slider
                seek.set(pos)

        root.after(200, update_seek)            #Update every 0.5 sec
    
    def update_album_art(song_path):
        label = ui["album_art"]                # Album art label ko access kiya jo UI se return hua tha.

        # extract album art
        img = extract_album_art(song_path)     # Metadata s album art extract kra

        if img:
            #Resize image
            img = img.resize((250, 250))
            img_tk = ImageTk.PhotoImage(img)

            #Update label
            label.config(image = img_tk, text = "")
            label.image  = img_tk
        
        else:
            #if no album art found
            label.config(image = "", text = "No Album Art", fg = "white")



    #Bind ui to function
    ui["open_btn"].config(command = open_file)
    ui["play_btn"].config(command = play_music)
    ui["pause_btn"].config(command = pause_music)
    ui["stop_btn"].config(command = stop_music)
    ui["next_btn"].config(command = next_song)
    ui["prev_btn"].config(command = prev_song)
    ui["volume_slider"].config(command = change_volume)
    
    seek_bar = ui["seek_bar"]
    seek_bar.bind("<Button-1>", on_seek_start)
    seek_bar.bind("<ButtonRelease-1>", on_seek_end)
    
    update_seek()
    # Start the event loop
    root.mainloop()                              #Tkinter event loop starts and window open rhegi untill someone closes it / isme bi function call kra h root window ka so that window open ho 


if __name__ == "__main__":                      #Taaki agar koi tumhari file ko module ki tarah import kare to app khud se chal na jaye.
    main()
