from core.scheduler import start

def main():
    jathis = ["Tisra", "Chathurasya", "Khanda", "Misra", "Sankeerna"]
    talas = ["Dhruva", "Matya", "Rupaka", "Jhampa", "Triputa", "Ata", "Eka"]

    print("Available Jathis:")
    for i, j in enumerate(jathis, 1):
        print(i, j)
    ji = int(input("Choose Jathi number: ")) - 1

    print("\nAvailable Talas:")
    for i, t in enumerate(talas, 1):
        print(i, t)
    ti = int(input("Choose Tala number: ")) - 1

    jathi = jathis[ji]
    thala = talas[ti]

    name = jathi + " " + thala  
    print("Selected Tala:", name)
    bpm=int(input("enter bpm: "))
    start(name,bpm=bpm)

if __name__ == "__main__":
    main()
