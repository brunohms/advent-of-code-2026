waypoints = 'roygbvroygbv'
order = 'rvbgyo'

with open('input.txt', encoding='utf-8') as f:
    program = f.read().strip()

new_program = ''
for i in order:
    count = program.count(i)
    new_program += i * count

program = new_program

sum = 0
pos = 'r'

for i in program:
    aux = waypoints[waypoints.index(pos) + 1:]
    sum += aux.index(i) + 1
    pos = i

print(sum)
