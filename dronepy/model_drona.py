import numpy as np
from math import pi

rho = 1.204 # Gęstość powietrza (0% wet 20C 1atm)
v = 1


# Opory powietrza (osobno dla drona i pudełka)

Cxdrone = 1
Cxbox = 1
Aodrone = 1
Aobox = 1

Fodrone = 0.5 * Cxdrone * rho * Aodrone * v**2
Fobox = 0.5 * Cxbox * rho * Aobox * v**2



# Opry siły noścnej

Al = 1
Clift = 1
Cd0 = 1
Ar = 1
ef = 1

Cdi = Clift**2 / (pi * Ar * ef)
Cd = Cd0 + Cdi

Fd = 0.5 * Cd * rho * Al * v**2



# Pozostałe siły
Fw = 1  # Siły oddziaływania wiatru - Przeliczyć z prędkości wiatru jako strumień masy?
Fc = 1  # Siła ciągu silników drona



# TO DO:
# - punkt startowy
# - punkt końcowy
# - siła wypadkowa w każdym punkcie trasy
# - przecałkować leapfrogiem ile to czasu zajmie
# ? zagadnienei optymalizacyjne - stły ciąg vs zmienny ciąg ?