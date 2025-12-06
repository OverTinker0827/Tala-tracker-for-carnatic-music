

#struct is a list with I for laghu, O for dhruta and U for anudhruta
taalas={"dhruva":["I","O","I","I"],"roopaka":["O","I"],"triputa":["I","O","O"]}
jaathis={"chathurasya":4}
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

