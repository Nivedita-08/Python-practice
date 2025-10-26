#1+1/2+1/3……..1/10

n = 10
harmonic_sum = 0

for i in range(1, n + 1):
    harmonic_sum += 1 / i

print("The sum of the harmonic series up to 1/10 is:", harmonic_sum)