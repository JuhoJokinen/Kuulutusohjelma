import os
import uuid
import tkinter as tk
import customtkinter
from tkinter import ttk
from tkinter.simpledialog import askstring
from tkinter import *
from tkinter import messagebox
from tkinter.messagebox import askyesno
from datetime import datetime
from CTkMessagebox import CTkMessagebox


from dotenv import load_dotenv
from elevenlabs import VoiceSettings
from elevenlabs.client import ElevenLabs

load_dotenv()

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
elevenlabs = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY"),
)

#Sovelluksen alustus
class App(tk.Tk):
   def __init__(self):
      super().__init__()


#def text_to_speech_file(text: str) -> str:
def text_to_speech_file(teksti, tNimi, id, kNimi):
    defaultHomepath = os.path.expanduser("~")
    
    aani = combo.get()
    if os.path.exists(defaultHomepath + "/Desktop/Kuulutukset/" + kNimi + "/" + tNimi + "_" + aani + ".mp3"):
        if askyesno(title='confirmation', message='Tiedosto on jo olemassa. Haluatko korvata sen?'):
            print("")
        else:
            return
    
    #Luo polun tiedostolle riippuen siitä miten tallennetaanko tiedosto kansioon vai ei.
    try:
        os.mkdir(defaultHomepath + "/Desktop/Kuulutukset/" + kNimi)
        save_file_path = defaultHomepath + "/Desktop/Kuulutukset/" + kNimi + "/" + tNimi + "_" + aani + ".mp3"
    except FileExistsError:
        save_file_path = defaultHomepath + "/Desktop/Kuulutukset/" + kNimi + "/" + tNimi + "_" + aani + ".mp3"
    except:
        save_file_path = defaultHomepath + "/Desktop/Kuulutukset/" + tNimi + "_" + aani + ".mp3"
    
        
    # Calling the text_to_speech conversion API with detailed parameters
    response = elevenlabs.text_to_speech.convert(
        voice_id=id, 
        output_format="mp3_22050_32",
        text=teksti,
        model_id="eleven_multilingual_v2", # use the turbo model for low latency
        # Optional voice settings that allow you to customize the output
        
        voice_settings=VoiceSettings(
            stability=0.0,
            similarity_boost=1.0,
            style=0.0,
            use_speaker_boost=True,
            speed=0.8,
        ),
    )
        
    # Writing the audio stream to the file
    with open(save_file_path, "wb") as f:
        for chunk in response:
            if chunk:
                f.write(chunk)
                
    CTkMessagebox(title="Huomio", message="Kuulutus on luotu! Se löytyy *Kuulutukset* kansiosta.")

    print(f"A new audio file was saved successfully at {save_file_path}")

    # Return the path of the saved audio file
    return save_file_path


def submit():

    #Ottaa arvot tekstikentistä
    TNimi = tNimi.get()
    Teksti = teksti.get()
    KNimi = kNimi.get()
    aani = combo.get()
    
    #Muuttaa nimet id-arvoiksi jotka laitetaan apiin.
    if aani == "Miika":
        id = "fC33e0BIKA7wWK2MeARj"
    elif aani == "Jukka":
        id = "GdUwr3tVJwSb22ROvLCr"
    elif aani == "Ralli":
        id = "dlbXHgJnwobU5JdZ8F5M"
    elif aani == "Clyde":
        id = "2EiwWnXFnvU5JabPnv8n"
    elif aani == "Aria":
        id = "9BWtsMINqrJLrRacOk9x"
    elif aani == "Roger":
        id = "CwhRBWXzGAHq8TQ4Fs17"
    elif aani == "Rachel":
        id = "21m00Tcm4TlvDq8ikWAM"
    elif aani == "Sarah":
        id = "EXAVITQu4vr4xnSDxMaL"
    elif aani == "Laura":
        id = "FGY2WhTYpPnrIDTdsKH5"
    elif aani == "Thomas":
        id = "GBv7mTt0atIp3Br8iCZE"
    elif aani == "Charlie":
        id = "IKne3meq5aSn9XLyUdCD"
    elif aani == "George":
        id = "JBFqnCBsd6RMkjVDRZzb"
    elif aani == "Callum":
        id = "N2lVS1w4EtoT3dr4eOWO"
    elif aani == "Charlotte":
        id = "XB0fDUnXU5powFXDhCwa"

    #Tarkistaa onko kansion nimi oikeassa muodossa. Jos on tekee API kutsun.
    if tarkistaNimi(KNimi) and tarkistaTNimi(TNimi) and tarkistaTeksti(Teksti):
        text_to_speech_file(Teksti, TNimi, id, KNimi)

def tarkistaTeksti(teksti):
    if len(teksti) > 0:
        return True
    else:
        CTkMessagebox(title="Virhe",
        message="Kuulutettavaa tekstiä ei ole",
        bg_color="darkred",
        fg_color="darkred",
        text_color="white",
        title_color="white")
        return False
        

def tarkistaNimi(nimi):
    
    vnimi = ""
    
    #Jos kansiokenttä on tyhjä, lopettaa funktion arvolla true.
    if len(nimi) == 0:
        return True
    
    #tarkistaa nimen pituuden
    if len(nimi) != 5:
        CTkMessagebox(title="Virhe",
        message="Kansion nimen tulee olla '00:00' muodossa.",
        bg_color="darkred",
        fg_color="darkred",
        text_color="white",
        title_color="white")
        return False
    
    vnimi += nimi[0]
    vnimi += nimi[1]
    vnimi += nimi[3]
    vnimi += nimi[4]
    
    #Katsoo saako annetusta kansionimesta tehtyä luettavan ajan.
    try: 
        datetime.strptime(vnimi, '%H%M')
        return True
    except ValueError:
        CTkMessagebox(title="Virhe",
        message="Anna aika 24 tunnin muodossa.",
        bg_color="darkred",
        fg_color="darkred",
        text_color="white",
        title_color="white")
        return False

def tarkistaTNimi(nimi):
    
    #Katsoo onko teidostonimeä annettu
    if len(nimi) > 0:
        return True
    else:
        CTkMessagebox(title="Virhe",
        message="Tiedostonimi ei saa olla tyhjä",
        bg_color="darkred",
        fg_color="darkred",
        text_color="white",
        title_color="white")
        return False        

if __name__ == "__main__":

    #GUI elementtien luonti ja asettelu
    
    customtkinter.set_appearance_mode("dark")
    app = customtkinter.CTk()
    app.title("Kuulutusgeneraattori")

    teksti=tk.StringVar()
    tNimi=tk.StringVar()
    kNimi=tk.StringVar()

    app.geometry("450x400")
    
    raami = customtkinter.CTkFrame(app)
    raami.pack(fill = BOTH, expand = YES)
    
    L1 = customtkinter.CTkLabel(raami, text="Tiedoston nimi")
    L1.pack( side = TOP)
    TNimiKentta = customtkinter.CTkEntry(raami, textvariable = tNimi)
    TNimiKentta.pack(side = TOP, fill=BOTH, pady = 10)

    L2 = customtkinter.CTkLabel(raami, text="Kuulutettava teksti")
    L2.pack( side = TOP)
    TekstiKentta = customtkinter.CTkEntry(raami, textvariable = teksti)
    TekstiKentta.pack(side = TOP, fill=BOTH, pady = 10)
    
    L3 = customtkinter.CTkLabel(raami, text="Kuulutuksen ajoitus")
    L3.pack( side = TOP)
    KNimiKentta = customtkinter.CTkEntry(raami, textvariable = kNimi)
    KNimiKentta.pack(side = TOP, fill=BOTH, pady = 10)

    L3 = customtkinter.CTkLabel(raami, text="Kuuluttajan ääni")
    L3.pack( side = TOP)
    aanet = ["Miika", "Jukka", "Ralli", "Clyde", "Aria", "Rachel", "Sarah", "Laura", "Thomas", "Charlie", "George", "Callum"]
    combo = customtkinter.CTkComboBox(raami, values = aanet)
    combo.set("Miika")
    combo.pack(side = TOP)

    nappi = customtkinter.CTkButton(raami, text = "generoi kuulutus", command = submit)
    nappi.pack(side = TOP, pady = 20)

    #nämä rivit tekee sizegripin
    #sizegrip = ttk.Sizegrip(raami)
    #sizegrip.pack(expand = True, fill = tk.BOTH, anchor = tk.SE)
    #raami.pack(padx = 10, pady = 10, expand = True, fill = tk.BOTH)
    
    
    #Aloittaa ohjelman
    app.mainloop()    

