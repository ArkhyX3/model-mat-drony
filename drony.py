
import math
from Vector2 import Vector2
#from Vector3 import vector3
#stałe
kier_wiatru = Vector2(1, 0)
pred_wiatru = 10
#F oporu = 1/2 ro_pow * C_oporu * A_drona * V^2
#Prędkośc 
v_drona_zadane = Vector2.Vector2(100,0)
v_drona_prawdziwe = v_drona_zadane - (kier_wiatru * pred_wiatru)
lista_sprzętu: dict = {} #lista equipmentu i ile będą zużywac watogodzin (asumując że są włączone cały czas)
Bat_Sprzętu = 2000 #Wh, asumując że lodówka/termometr etc etc będą na oddzielnym zasilaniu
#wstępny wzór P_Zużyta [Wh] = E(V * I * t (czas lotu)) -> P_Zużyta [Wh] = E
t_start = 5
t_laduj = 5
t_lot = 50
t_caly_s = (t_start + t_laduj + t_lot) * 60
