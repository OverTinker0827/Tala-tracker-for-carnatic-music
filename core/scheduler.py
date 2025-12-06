import time,sched
from audio import play
from structures import get_tala
s=sched.scheduler(time.time,time.sleep)
name="chathurasya triputa"



def get_struct(name):
    return get_tala(name)
struct=get_struct(name)
print(struct)


def trigger(bpm=360):
    next_tick = time.perf_counter()
    last_time = time.perf_counter()
    state=1
    index=0
    dur=60/bpm
    count=0
    while True:
        
        now = time.perf_counter()
        delta = now - last_time
        last_time = now
        real_bpm = 60 / delta if delta > 0 else 0
        print(f"Δt={delta:.6f}s  Real BPM={real_bpm:.2f}")
        if state:
            count+=1
            play(state)
            state=not state

        else:
            count+=1
            play(state)
            if count==struct[index][1]:
                index+=1
                count=0
                state=not state
                if index==len(struct):
                    index=0
        next_tick+=dur
        delay=next_tick-time.perf_counter()
        if delay>0:
            time.sleep(delay)
trigger()



