
import math
import numpy as np
import matplotlib as mplt
#stałe
droga_km = 100
maks_czas_m = 60

droga_m = droga_km * 1000
#wiatr
K_W = np.array([-1.0, 0])#kierunek relatywny do drona, dla drona lecącego [1,0], wiatr [-1,0] wieje WPROST w drona
S_W_kmh = np.array([0, 0.2, 0.4, 0.6, 3.0, 5.0, 8, 10, 15]) #km/h
S_W_ms = S_W_kmh / 3.6 #m/s
V_W_ms = np.column_stack((S_W_ms * K_W[0], S_W_ms * K_W[1])) #w m/s
#F oporu = 1/2 ro_pow * C_oporu * A_drona * V^2
#Prędkośc 
#T(V_a) =
S_Dr_kmh = 100 #km/h
S_Dr_ms = S_Dr_kmh/3.6
K_Dr = np.array([1.0, 0.0])
V_Dr_gs = (S_Dr_ms * K_Dr) + V_W_ms #prędkośc rel. do ziemi
T_All = np.zeros([9,1])
print("Prędkośc drona wzgl ziemi")
print(V_Dr_gs) #jest git smile
for i in range(V_Dr_gs.shape[0]):
    T_All[i] = droga_km/math.sqrt(V_Dr_gs[i, 0]*V_Dr_gs[i, 0] + V_Dr_gs[i, 1]*V_Dr_gs[i, 1]) / 3.6 * 60#Skalar prędkości / droge = czas
    print("i = ", i, " T_All[i] = ", T_All[i])
print("Czasy [s]: ", T_All)
#todo; pomęczyc Kozłows. żeby wytłumaczył czy mamy jakoś specjalnie robic symulacje oporu powietrza



#do zurzycia energii to będzie pozniej robione
#do tego potrzeba minimal equipment list ale to zgaduje że to ma byc model zurzycia Bat_Sprzętu
#do modelu zurzycia energii drona trzbea dane z drona
lista_sprzętu: dict = {} #lista equipmentu i ile będą zużywac watogodzin (asumując że są włączone cały czas)
Bat_Sprzętu = 2000 #Wh, asumując że lodówka/termometr etc etc będą na oddzielnym zasilaniu
#wstępny wzór P_Zużyta [Wh] = E(V * I * t (czas lotu)) -> P_Zużyta [Wh] = E
t_start = 5
t_laduj = 5
t_lot = 50
t_caly_s = (t_start + t_laduj + t_lot) * 60
