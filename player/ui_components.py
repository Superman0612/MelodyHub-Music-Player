import tkinter as tk

def create_ui(root):
    # Top Frame
    top_frame = tk.Frame(root, bg = '#1e1e1e')       #root:- isko main window ke ander create kr rhe hai
    top_frame.pack(fill = "x", pady = 10)              #.pack():- tkinter ko bolo ki ye frame window m display krdo

    btn_open = tk.Button(top_frame, text = "Open File", width = 12, bg = "#333", fg = "white")
    btn_open.pack(side = "left", padx = 10)
    
    #Album Art Frame
    center_frame = tk.Frame(root, bg = "#1e1e1e")           #center area k liye box frame krta h
    center_frame.pack(expand = True)                          # frame gets possible vertical space 

    #Placeholder image box
    album_art = tk.Label(
        center_frame,
        text = "Album Art",
        bg = "#444",
        fg = "white",
        width = 30,
        height = 15
        
    )
    album_art.pack(pady = 20)

    #Bottom Frame
    
    bottom_frame = tk.Frame(root, bg = "#1e1e1e")
    bottom_frame.pack(fill = "x", pady = 10)                #fill = "x" it means horizontally full stretch 

    #----------- CONTROLS------------
    btn_play = tk.Button(bottom_frame, text = "Play", width = 8, bg = "#333", fg = "white")
    btn_pause = tk.Button(bottom_frame, text = "Pause ||", width = 8, bg = "#333", fg = "white")
    btn_stop = tk.Button(bottom_frame, text = "Stop", width = 8, bg = "#333", fg = "white")
    btn_prev = tk.Button(bottom_frame, text = "Prev", width = 8, bg = "#333", fg = "white")
    btn_next = tk.Button(bottom_frame, text = "next", width = 8, bg = "#333", fg = "white")

    btn_play.pack(side = "left", pady = 10)
    btn_pause.pack(side = "left", pady = 10)
    btn_stop.pack(side = "left", pady = 10)
    btn_next.pack(side = "right", pady = 10)
    btn_prev.pack(side = "right", pady = 10)

    #----Volume Slider----
    volume_slider = tk.Scale(
        bottom_frame,
        from_ = 0,
        to = 100,
        orient = "horizontal",
        label = "Volume",
        bg = "#1e1e1e",
        fg = "white",
        troughcolor = '#555',
        highlightthickness=0,
        length = 150
    )
    volume_slider.pack(side = "right", padx = 20)

    #----Seek Bar----
    seek_bar = tk.Scale(
        root,
        from_ = 0,
        to = 100,
        orient = "horizontal",
        length = 400,
        bg = "#1e1e1e",
        fg = "white",
        troughcolor = "#333",
        highlightthickness = 0
    )
    # seek_bar.pack(side = "left", padx = 10, pady = 10)
    seek_bar.pack(fill = "x", pady = 8)
    
    # Return UI Components:         #return ni krenge toh jo main.py m binding kri h buttons ko link kra h wo impossible ho jayega link krna 
    return{                         # return ni krenge toh main.py m use ni kr payenge simple
        "open_btn" : btn_open,
        "play_btn": btn_play,
        "pause_btn": btn_pause,
        "stop_btn": btn_stop,
        "volume_slider": volume_slider,
        "album_art": album_art,
        "prev_btn" : btn_prev,
        "next_btn" : btn_next,
        "seek_bar": seek_bar
    }