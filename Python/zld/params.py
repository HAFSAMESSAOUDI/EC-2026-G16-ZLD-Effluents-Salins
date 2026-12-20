"""Paramètres du procédé. Valeurs par défaut = DWSIM (cristali_dwsim) + article de Chen et al. (2021)."""
from dataclasses import dataclass, asdict


@dataclass
class Params:
    # Alimentation (DWSIM : S1_BRINE)
    X_F: float = 0.07          # salinité de l'alimentation, kg/kg
    T_F: float = 30.0          # °C
    m_F: float = 0.75          # kg/s (utilisé si mode "débit imposé")
    # MED
    N: int = 5                 # nombre d'effets
    T_H: float = 75.0          # température de la vapeur de chauffe, °C
    UA_eff: float = 50000.0    # W/K par effet (DWSIM : 1000 W/m2K x 50 m2)
    UA_cond: float = 50000.0   # W/K condenseur MED
    # Eau de refroidissement (DWSIM : 20 kg/s à 25 °C)
    m_cw_med: float = 20.0     # kg/s
    m_cw_cryst: float = 20.0   # kg/s
    T_cw: float = 25.0         # °C
    # Cristalliseur
    UA_heater: float = 25000.0   # W/K
    UA_cond_cryst: float = 25000.0
    R_c: float = 0.90          # taux de cristallisation
    X_max_MED: float = 0.26    # salinité visée en sortie MED (< saturation)
    # Pompes
    eta_pump: float = 0.75
    dP_feed: float = 0.5e5     # Pa, alimentation par effet
    dP_cw: float = 2.0e5       # Pa, eau de refroidissement
    dP_dist: float = 0.5e5     # Pa, extraction du distillat
    dP_recirc: float = 1.5e5   # Pa, recirculation cristalliseur
    # Exergie
    T_0: float = 25.0          # °C, état de référence
    # Économie (tableau 6 de l'article)
    life: float = 30.0
    interest: float = 0.05
    availability: float = 0.90
    steam_price: float = 8.0   # $/t
    elec_price: float = 0.065  # $/kWh
    U_evap_cond: float = 3000.0  # W/m2K pour condenseurs et réchauffeur (hypothèse)

    def dict(self):
        return asdict(self)
