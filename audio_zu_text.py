import os
import whisper

m = whisper.load_model("medium")

path = os.getcwd() + "\\" + "audio_files"
file_path = r'hier den Pfad angeben'
file_names = os.listdir(file_path)

print(file_names)

for c, file in enumerate(file_names):
    text = m.transcribe(file_path + '\\' + file)

    if type(text['text']) == str:
        with open(f"{file.split('.')[0]}.txt", "w", encoding="utf-8") as f:
            f.write(text['text'])