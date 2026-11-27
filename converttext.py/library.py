import pyttsx3
def text_convert():
    engine = pyttsx3.init()
    engine.setProperty('rate',170)
    engine.setProperty('volume',1.0)
    voices = engine.getProperty('voices')
    audio = input("enter the text that you want to covert it: ")
    n =0
    for voice in voices:
        print(f"{voice.name}")
        engine.setProperty('voice',voices[n].id)
        engine.say(audio)
        engine.runAndWait()
        n+=1
    engine.save_to_file(audio,"save.mp3")
        
        
        