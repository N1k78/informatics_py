for a in (True, False):
    for b in (True, False):
        print(a, b, "| б:", a or not a and b)
        
for a in (True, False):
    for b in (True, False):
        print(a, b, "| г:", not a or not b)