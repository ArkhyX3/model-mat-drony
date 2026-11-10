
import math
import numpy as np
import matplotlib as mplt
#stałe
droga_km = 100
maks_czas_m = 60

droga_m = droga_km * 1000
#wiatr
kier_wiatru = np.array([1.0, 0.0]) #kierunek relatywny do drona, dla drona lecącego [1,0], wiatr [-1,0] wieje WPROST w drona
predkosci_wiatrow = np.array([0, 0.2, 0.4, 0.6, 1.0, 1.6, 2.6, 4.2, 6.8]) #km/h
vel_wiatru_kierunkowy = np.column_stack((predkosci_wiatrow * 1000 * kier_wiatru[0], predkosci_wiatrow * 1000 * kier_wiatru[1])) #w m/s

#F oporu = 1/2 ro_pow * C_oporu * A_drona * V^2
#Prędkośc 
predkosc_drona_km = 100 #km/h
predkosc_drona_m = predkosc_drona_km*1000
kier_drona = np.array([1.0, 0.0])

rzecz_predkosc_drona = (predkosc_drona_m * kier_drona) + vel_wiatru_kierunkowy
print(rzecz_predkosc_drona)
rzecz_predkosc_drona_skalar = np.column_stack(rzecz_predkosc_drona[0]/10 + rzecz_predkosc_drona[1]/10)
##todo; pomęczyc Kozla jak jakie było by C dla tego drona



#do zurzycia energii to będzie pozniej robione
lista_sprzętu: dict = {} #lista equipmentu i ile będą zużywac watogodzin (asumując że są włączone cały czas)
Bat_Sprzętu = 2000 #Wh, asumując że lodówka/termometr etc etc będą na oddzielnym zasilaniu
#wstępny wzór P_Zużyta [Wh] = E(V * I * t (czas lotu)) -> P_Zużyta [Wh] = E
t_start = 5
t_laduj = 5
t_lot = 50
t_caly_s = (t_start + t_laduj + t_lot) * 60
