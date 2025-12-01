with open('input.csv', 'r') as file:
    lines = file.readlines()
start = 50
counter = 0
lijevi = 0
desni = 0
for line in lines:
    if line[0] == 'R':
        start += int(line[1:])
    else:
        start -= int(line[1:])
    while start < 0:
        start = 100 + start
        counter +=1       
    while start > 100:
        start = start - 100
        counter +=1       
    if start == 0 or start == 100:
        counter += 1
print(counter)
