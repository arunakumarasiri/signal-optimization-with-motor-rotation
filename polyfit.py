import numpy as np
from numpy.polynomial import Polynomial
import matplotlib.pyplot as plt

wavenumber = '2180'

filename = rf'C:\Users\aruna\Nextcloud\PNA\supporting\Aruna PNA\0000 Post submission\PNA angle optimize\000 data\20250716_{wavenumber}_45.txt'

x_values, y_values = np.loadtxt(filename, unpack=True)

degree = 3

coeffs = np.polyfit(x_values, y_values, degree)
poly = np.poly1d(coeffs)


x_dense = np.linspace(min(x_values), max(x_values), 1000)
y_dense = poly(x_dense)


max_index = np.argmax(y_dense)
max_y = y_dense[max_index]
max_x = x_dense[max_index]

print(f"Maximum Y value (extrapolated): {max_y}")
print(f"Corresponding X value: {max_x}")


plt.plot(x_values / 100, y_values, 'ko', label='Original data')
plt.plot(x_dense / 100, y_dense, 'k', label=f'Polynomial Fit (deg {degree})')
plt.plot(max_x / 100, max_y, 'ro', label='Maximum Point')
plt.legend()
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Polynomial Fit and Maximum')
plt.savefig(f'polyfit_45_{wavenumber}.png', dpi = 600)

# 3101.1011011011014
# 3886.8868868868867