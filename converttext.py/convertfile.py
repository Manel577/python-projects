import pyttsx3
def file_covert():
    try:
        name_file = input("write the name of the file")
        file = open(name_file,"r")
        text = file.read()
        if text == "":
            raise ValueError("the file is empty")
        engine = pyttsx3.init()

        engine.setProperty('rate',170)
        engine.setProperty('volume',1.0)
        voices = engine.getProperty('voices')

        n =0
        for voice in voices:
            print(f"{voice.name}")
            engine.setProperty('voice',voices[n].id)
            engine.say(text)
            engine.runAndWait()
            n+=1
        engine.save_to_file(text,"save.mp3")

    except FileNotFoundError:
        print("File not found")

    
    
