import numpy as np

r = 0.262079                         # correlation(water, 'mm_precipitation', 'OBS_VALUE')
mu_y, sd_y = 0.919016, 0.464763      # OBS_VALUE (y)
mu_x, sd_x = 1010.4, 752.475         # mm_precipitation (x)

slope = r * sd_y / sd_x              # 0.000161872
intercept = mu_y - slope * mu_x      # 0.755461
prediction = slope * 700 + intercept # 0.868771

print(slope, intercept, prediction)
