import numpy as np
import simpleaudio as sa
import soundfile as sf
from pydub import AudioSegment
def play_tone_sine(freq, duration=0.2):
    sample_rate = 44100
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    tone = np.sin(freq * 2 * np.pi * t)
    audio = (tone * 32767).astype(np.int16)
    sa.play_buffer(audio, 1, 2, sample_rate)

def play_tone_square(freq, duration=0.2):
    sample_rate = 44100
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    tone = np.sign(np.sin(freq * 2 * np.pi * t))   # square wave from sine
    audio = (tone * 32767).astype(np.int16)
    sa.play_buffer(audio, 1, 2, sample_rate)


def load_buffer(filename,dur=0.2):
    audio = AudioSegment.from_file(filename)
    

    audio = audio.set_channels(1).set_frame_rate(44100)
    data = np.array(audio.get_array_of_samples(), dtype=np.int16)
    

    max_samples = int(dur * 44100)
    if len(data) > max_samples:
        data = data[:max_samples]  
    
    # Return play function
    def play():
        sa.play_buffer(data, 1, 2, 44100)  
    return play
high=load_buffer("../assests/audio/high.mp3")
low=load_buffer("../assests/audio/low.mp3")
def play(state):
    
    if state:
        high()
    else:
        low()

