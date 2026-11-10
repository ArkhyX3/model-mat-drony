
import math
import numpy as np
import matplotlib as mplt
#stałe
droga_km = 100
maks_czas_m = 60

droga_m = droga_km * 1000
#wiatr
K_W = np.array([-1.0, 0])#kierunek relatywny do drona, dla drona lecącego [1,0], wiatr [-1,0] wieje WPROST w drona
S_W_kmh = np.array([0, 0.2, 0.4, 0.6, 1.0, 1.6, 2.6, 4.2, 6.8]) #km/h
S_W_ms = S_W_kmh * 1000/3600 #m/s
V_W_ms = np.column_stack((S_W_ms * K_W[0], S_W_ms * K_W[1])) #w m/s
print("Kierunkoy wiatr")
print(V_W_ms)
print(V_W_ms.size)
#F oporu = 1/2 ro_pow * C_oporu * A_drona * V^2
#Prędkośc 
S_Dr_kmh = 100 #km/h
S_Dr_ms = S_Dr_kmh*1000
K_Dr = np.array([1.0, 0.0])
V_Dr_gs = (S_Dr_ms * K_Dr) + V_W_ms
print("Prędkośc drona wzgl ziemi")
print(V_Dr_gs) #jest git smile
#V_Dr_gs_skalar = np.column_stack(rzecz_predkosc_drona[0]/10 + rzecz_predkosc_drona[1]/10)
##todo; pomęczyc Kozla jak jakie było by C dla tego drona



#do zurzycia energii to będzie pozniej robione
lista_sprzętu: dict = {} #lista equipmentu i ile będą zużywac watogodzin (asumując że są włączone cały czas)
Bat_Sprzętu = 2000 #Wh, asumując że lodówka/termometr etc etc będą na oddzielnym zasilaniu
#wstępny wzór P_Zużyta [Wh] = E(V * I * t (czas lotu)) -> P_Zużyta [Wh] = E
t_start = 5
t_laduj = 5
t_lot = 50
t_caly_s = (t_start + t_laduj + t_lot) * 60
