import os
import uuid
import tkinter as tk
import customtkinter
from tkinter import ttk
from tkinter.simpledialog import askstring
from tkinter import *
from playsound3 import playsound
from datetime import datetime, timedelta
from random import randrange
import time
import sys
import logging

logger = logging.getLogger(__name__)


class App(tk.Tk): #Alustaa käyttöliittymän
   def __init__(self):
      super().__init__()

def aika(): #Katsoo päivämäärän ja kellonajan.
	nyt = datetime.now()
	
	return nyt

def klikki(): #Sulkee ohjelman
    sys.exit()

def klikki2():
    playsound(path + "/1/koe5.mp3")
    testilista = sorted(os.listdir(path))
    print(testilista)
    print(testilista[2])
    
def tarkistaAika(): #katsoo missä kohtaa päivää ollaan menossa ja hyppää oikeaan kuulutukseen.
    global laskin
    
    try:
        if aika().hour > ajat[laskin].hour: 
            laskin += 1
            tarkistaAika()
        if aika().hour == ajat[laskin].hour and aika().minute > ajat[laskin].minute: 
            laskin += 1
            tarkistaAika()
    except:
        print(laskin)
                

def kuulutus(): #Ohjelman päälogiikka joka pyörii kokoajan.

    global laskin #Laskuri joka pitää kirjaa monennessako kuulutuksessa ollaan menossa.
    global aikaNyt
    global seuraava
    
    if aika().weekday() < 5: #Katsoo viikonpäivän ja tekee kuulutukset jos ei ole lauantai tai sunnuntai.
        
        if laskin == len(kansiot): #Katsoo että onko kaikki kuulutukset tehty ja jos on, niin tekee nollauksen seuravaa päivää varten.
                laskin = 0
        try:
            seuraava = ajat[laskin].strftime("%H") + ":" + ajat[laskin].strftime("%M") #Näyttää milloin seuraava kuulutus tapahtuu
            soitettavat = os.listdir(path + kansiot[laskin]) #Lisää kansion sisällä olevat .mp3 tiedostot listaan
        except:
            print()
        if aika().hour == ajat[laskin].hour and aika().minute == ajat[laskin].minute and aika().second < 3: #Tarkistaa täsmääkö tämänhetkinen aika kuulutuksen aikaa.
                print("soitetaan")
                try:
                    playsound(defaultHomepath + "/.airport_announcement_long_-5.mp3")
                    playsound(path + kansiot[laskin] + "/" + soitettavat[randrange(len(soitettavat))]) #Valitsee sattumanvaraisesti mikä tiedosto kansion sisältä soitetaan ja soittaa sen.
                    laskin += 1 #Nostaa laskinta yhdellä kun yksi kuulutus on tehty.
                    logger.info('kuulutus tapahtunut') #lokiin kirjoitus
                except Exception as e:
                    laskin += 1
                    logger.exception("VIRHE! Kuulutus ei tapahtunut: %s" % str(e)) #lokiin kirjoitus
                    
    aikaNyt = aika().time().strftime("%H:%M:%S") #Näyttää tämänhetkisen ajan
    
    seuraava2.configure(text = seuraava)
    
    liveAika.configure(text = aikaNyt)
    

    app.after(1000, kuulutus) #Kutsuu itseään jotta logiikka toimii loopilla.

if __name__ == "__main__":

    #GUI elementtien luonti ja asettelu.
    customtkinter.set_appearance_mode("dark")

    app = customtkinter.CTk()
    app.title("Kuulutusajastin")

    app.geometry("450x500")
        
    raami = customtkinter.CTkFrame(app)
    raami.pack(fill = BOTH, expand = YES)

    aikaNyt = ""
    kuulutettava = ""
    
    varoitus = customtkinter.CTkLabel(raami, text = """Kuulutukset toimivat vain 
kun tämä ohjelma on auki.""")
    varoitus.pack(side = TOP)

    liveAika = customtkinter.CTkLabel(raami, text = aikaNyt)
    liveAika.pack(side = TOP, pady = 20)

    seuraava = customtkinter.CTkLabel(raami, text = "seuraava kuulutus on:")
    seuraava.pack(side = TOP)

    seuraava2 = customtkinter.CTkLabel(raami, text = kuulutettava)
    seuraava2.pack(side = TOP)

    nappi = customtkinter.CTkButton(raami, text = "sulje", command = klikki)
    nappi.pack(side = TOP, pady = 40)

    seuraava = customtkinter.CTkLabel(raami, text = """Tehdäksesi muutoksia kuulutuksiin,
    sulje tämä ikkuna, tee muutokset Kuulutukset kansioon,
ja avaa ohjelma uudestaan.
(Käyttöohjeet ja kansio ovat työpöydällä)""")
    seuraava.pack(side = TOP)

    #Arvojen alustusta.

    defaultHomepath = os.path.expanduser("~")
    
    path = defaultHomepath + "/Desktop/Kuulutukset/"

    tunti = 0
    minuutti = 0
    i = 0
    laskin = 0


    try:
        print("testi")
        kansiot = sorted(os.listdir(path)) #Laittaa kansiot listaan järjestyksessä
        ajat = []
        print(kansiot)
        #Katsoo kansioiden nimistä milloin kuulukset pitää tehdä ja laittaa ne järjestyksessä listaan. 
        for x in kansiot:
            aika1 = kansiot[i]
            tunti = int(aika1[0] + aika1[1])
            minuutti = int(aika1[3] + aika1[4])
            ajat.append(datetime(2000,1,1,tunti,minuutti))
            i += 1
        print("testi3")
        tarkistaAika()

        print(ajat)
        app.after(1000, kuulutus) 
    except:
        seuraava2.configure(text = "Kuulutuksia ei ole")
    
    #Lokin luonti    
    logging.basicConfig(filename="loki.log", format='%(asctime)s %(message)s', level=logging.INFO)
    logger = logging.getLogger()
        
    app.mainloop()  

    
