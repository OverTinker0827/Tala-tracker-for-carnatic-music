import numpy as np
import simpleaudio as sa
import soundfile as sf
from pydub import AudioSegment



def load_buffer(filename,dur=0.2):
    audio = AudioSegment.from_file(filename)
    

    audio = audio.set_channels(1).set_frame_rate(44100)
    data = np.array(audio.get_array_of_samples(), dtype=np.int16)
    

    max_samples = int(dur * 44100)
    if len(data) > max_samples:
        data = data[:max_samples]  
    

    def play():
        sa.play_buffer(data, 1, 2, 44100)  
    return play
high=load_buffer("./assests/audio/high.mp3")
low=load_buffer("./assests/audio/low.mp3")
def play(state):
    
    if state:
        high()
    else:
        low()

