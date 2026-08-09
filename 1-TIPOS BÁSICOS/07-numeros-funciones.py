# librería math
# https://docs.python.org/3/library/math.html

import math

print(round(1.3))
print(round(1.5))
print(abs(-50))


print(math.ceil(1.1))
print(math.floor(1.9))

print(math.isnan(23))  # False
valor_raro = float('nan')
print(math.isnan(valor_raro))  # True
# print(math.isnan("23"))

print(math.pow(2, 3))
print(math.sqrt(9))
