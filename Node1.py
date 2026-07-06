def is_valid(aa):
    count = 0
    for i in range(len(aa)):
        if aa[i] == "(":
            count += 1
        elif aa[i] == ")":
            count -= 1
        if count == -1:
            return False
    if count > 0:
        return False
    return True

def complex(aa):
    d={}
    for i in range(len(aa)):
        if aa[i] == "(":
            d["("] =
