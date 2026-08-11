def addera(a, b):
    return a + b

def subtrahera(a, b):
    return a - b

def multiplicera(a, b):
    return a * b

def dividera(a, b):
    if b == 0:
        raise ValueError("Det går inte att dela med noll.")
    return a / b


