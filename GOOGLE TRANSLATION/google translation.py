from tkinter import *
from tkinter import ttk
from googletrans import Translator,LANGUAGES
# import asyncio



def change(text="type", src="English", dest="Hindi"):
    trans = Translator()
    trans1 = trans.translate(text, src=src, dest=dest)  # Synchronous call
    return trans1.text

def data():
    s = combo_source.get()
    d = combo_destination.get()
    msg = source_txt.get(1.0, END).strip()  # Get text input and remove extra spaces

    if not msg:
        destination_txt.delete(1.0, END)
        destination_txt.insert(END, "Please enter text to translate.")
        return

    textget = change(text=msg, src=s, dest=d)  # Call `change` synchronously
    destination_txt.delete(1.0, END)
    destination_txt.insert(END, textget)

root = Tk()
root.title("Translator")
root.geometry("500x700")
root.config(bg='Red')

lab_txt = Label(root,text='Translator',font=('Time New Roman',40,'bold'),bg='red')
lab_txt.place(x=100 , y=40 , height=50 , width=300)

frame = Frame(root).pack(side=BOTTOM)

lab_txt = Label(root,text='Source Text',font=('Time New Roman',20,'bold'),bg='red')
lab_txt.place(x=100 , y=100 , height=20 , width=300)

source_txt = Text(frame , font=('Time New Roman',20,'bold') , wrap=WORD)
source_txt.place(x=10 , y=130 , height=200 , width=480)

list_text = list(LANGUAGES.values())

combo_source = ttk.Combobox(frame , value = list_text)
combo_source.place(x=10 , y=350 , height=40 , width=150)
combo_source.set("English")

button = Button(frame , text='Translate',relief=RAISED , command=data)
button.place(x=170 , y=350 , height=40 , width=150)

combo_destination = ttk.Combobox(frame , value = list_text)
combo_destination.place(x=330 , y=350 , height=40 , width=150)
combo_destination.set("English")

lab_txt = Label(root,text='Destination Text',font=('Time New Roman',20,'bold'),bg='red')
lab_txt.place(x=100 , y=400 , height=20 , width=300)

destination_txt = Text(frame , font=('Time New Roman',20,'bold') , wrap=WORD)
destination_txt.place(x=10 , y=430 , height=200 , width=480)
root.mainloop()