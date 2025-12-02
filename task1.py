with open('input.csv', 'r') as file: 
    lines = file.readlines() 
start = 50  
counter2 = 0
counter1 = 0
for line in lines: 
    d = line[0]
    amt = int(line[1:])
    for _ in range(amt): 
        if d == 'L':
            start = (start -1 +100) %100 
        else: 
            start = (start+1) % 100 
        if start == 0: 
            counter2 += 1
    if start == 0: 
        counter1 += 1
print(counter1, counter2)