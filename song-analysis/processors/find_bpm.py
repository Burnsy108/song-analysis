import librosa

def find_bpm(y, sr):
    while True:
        try:
            tempo,x = librosa.beat.beat_track(y=y, sr=sr)
            bpm=0
            for i in tempo:
                bpm += i
                bpm = round(bpm)
            return bpm
        
        except Exception as e:
            print(f"Oops, something went wrong! {e}")
            print("Try again... \n")
            break