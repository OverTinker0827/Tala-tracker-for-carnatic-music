

#struct is a list with I for laghu, O for dhruta and U for anudhruta
taalas={"Dhruva":["I","O","I","I"],
        "Roopaka":["O","I"],
        "Triputa":["I","O","O"],
        "Eka":      ["I"],
        "Ata":      ["I", "I", "O", "O"],
        "Matya":    ["I", "O", "I"], 
        "Jhampa":   ["I", "U", "O"]
        }
jaathis = {
    "Tisra": 3,
    "Chathurasya": 4,
    "Khanda": 5,
    "Misra": 7,
    "Sankeerna": 9
}

def tala(jathi, struct):
    count=jaathis.get(jathi)
    temp=[]
    for i in struct:
        if i=="I":
            temp.append(["laghu",count])
        elif i=="O":
            temp.append(["dhruta",2])
        else:
            temp.append(["anu",1])
    return temp


def get_tala(name):
    parse=name.split()
    jathi,t=parse
    return tala(jathi,taalas.get(t))

