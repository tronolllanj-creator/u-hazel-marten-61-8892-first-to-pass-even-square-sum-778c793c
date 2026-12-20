from os import listdir
i_n = listdir('/input')[0]
data = open(f'/input/{i_n}', 'rb').read().split()
tot = 0
for t in data:
    if not (t[-1] & 1):
        v = int(t)
        tot += v ** 2
o_n = i_n[:-2] + 'out'
with open(f'/output/{o_n}', 'w') as f:
    f.write(str(tot) + '\n')
