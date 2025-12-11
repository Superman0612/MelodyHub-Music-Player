from mutagen.id3 import ID3
from PIL import Image
from io import BytesIO

def extract_album_art(path):
    """
    Extract album art image from MP3 file.
    Return PIL Image object or None.
    """
    try:
        tags = ID3(path)                    #MP3 k ander jitte bi ID3 tags h sbko load

        #search for embedded pictre frame
        for tag in tags.values():            # MP3 ke hr metadata frame ko loop krta h 
            if tag.FrameID == "APIC":       #album art tag  (PIC:attached picture)
                img_data = tag.data         # actual image bytes milti h
                img = Image.open(BytesIO(img_data)) #imgae files ko ek fake file m wrap kra so that PIL image will open
                return img.copy()
    except:                                # if no album art ya error ho toh crash mt kro
        pass

    return None