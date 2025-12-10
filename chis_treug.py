ch = int(input())
n = 0
for i in range (1, ch+1, 1):
	for j in range(1, i+1, 1):
		n += 1
		print(n, end=' ')
	print()
