import librosa

def grabfile():
    while True:
        try:
            file_path = input("Paste file path address here: ").strip('"')
            y, sr = librosa.load(file_path)
            return y, sr

        except Exception:
            print("Oops, encountered an error!")
            print("Please try again... \n")
