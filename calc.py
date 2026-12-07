import math

def pow(base,index):
    return math.pow(base,index)

def outline(lists):
    if isinstance(lists,list):
        result = []
        for item in lists:
            if isinstance(item,str):
                result.append(item)
            else:
                result.append(str(item))
        return ",".join(result)
    else:
        return "invalid data type"

def add(values):
    acc = values[0]
    for i in range(1,len(values)):
        acc = acc + values[i]

    return f"the sum of {outline(values)} is {acc}"

def sub(values):
    acc = values[0]
    for i in range(1,len(values)):
        acc = acc - values[i]

    return f"the sum of {outline(values)} is {acc}"



def div(values):
    if len(values) > 2:
        return "too many operands, only 2 needed"

    if values[1] == 0:
        return "cannot divide by zero"

    result = float(values[0] / values[1])
    return f"the division of {values[0]} by {values[1]} is {result}"

def mul(values):
    acc = values[0]
    for i in range(1,len(values)):
        acc = acc * values[i]

    return f"the sum of {outline(values)} is {acc}"




