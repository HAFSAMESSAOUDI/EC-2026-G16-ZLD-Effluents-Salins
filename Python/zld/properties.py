"""
Propriétés physiques (eau pure, saumure NaCl, solubilité, BPE).

Références
----------
- IAPWS-IF97, région 4 (saturation) : Psat(T) et Tsat(P).
- El-Dessouky & Ettouney (2002) : chaleur latente, enthalpie vapeur, cp de la saumure.
- Pitzer (1973) à 25 °C : coefficient osmotique et activité de NaCl (BPE, travail minimal).
- Chen et al. (2021), éq. 23 : solubilité de NaCl.
Unités : T en °C, P en Pa, salinité X en kg/kg, énergies en J.
"""
import math

R = 8.314462618
M_W = 0.018015      # kg/mol eau
M_NACL = 0.05844    # kg/mol NaCl

# ---------- Eau pure (IAPWS-IF97 région 4) ----------
_N = [0.11670521452767e4, -0.72421316703206e6, -0.17073846940092e2,
      0.12020824702470e5, -0.32325550322333e7, 0.14915108613530e2,
      -0.48232657361591e4, 0.40511340542057e6, -0.23855557567849,
      0.65017534844798e3]


def psat(T_c):
    """Pression de saturation de l'eau (Pa) à T (°C)."""
    T = T_c + 273.15
    n = _N
    th = T + n[8] / (T - n[9])
    A = th**2 + n[0] * th + n[1]
    B = n[2] * th**2 + n[3] * th + n[4]
    C = n[5] * th**2 + n[6] * th + n[7]
    return (2 * C / (-B + math.sqrt(B * B - 4 * A * C))) ** 4 * 1e6


def tsat(P_pa):
    """Température de saturation de l'eau (°C) à P (Pa)."""
    n = _N
    b = (P_pa / 1e6) ** 0.25
    E = b**2 + n[2] * b + n[5]
    F = n[0] * b**2 + n[3] * b + n[6]
    G = n[1] * b**2 + n[4] * b + n[7]
    D = 2 * G / (-F - math.sqrt(F * F - 4 * E * G))
    return (n[9] + D - math.sqrt((n[9] + D) ** 2 - 4 * (n[8] + n[9] * D))) / 2 - 273.15


def hfg(T_c):
    """Chaleur latente de vaporisation (J/kg)."""
    return (2501.897149 - 2.407064037 * T_c + 1.192217e-3 * T_c**2
            - 1.5863e-5 * T_c**3) * 1e3


def h_vap(T_c):
    """Enthalpie de la vapeur saturée (J/kg, réf. liquide à 0 °C)."""
    return (2501.689845 + 1.806916015 * T_c + 5.087717e-4 * T_c**2
            - 1.1221e-5 * T_c**3) * 1e3


def cp_vap():
    return 1900.0  # J/kg/K (surchauffe due au BPE)


# ---------- Saumure ----------
def cp_brine(T_c, X):
    """Capacité calorifique de la saumure (J/kg/K) ; X en kg/kg (El-Dessouky)."""
    S = X * 1000.0
    A = 4206.8 - 6.6197 * S + 1.2288e-2 * S**2
    B = -1.1262 + 5.4178e-2 * S - 2.2719e-4 * S**2
    C = 1.2026e-2 - 5.3566e-4 * S + 1.8906e-6 * S**2
    D = 6.8777e-7 + 1.517e-6 * S - 4.4268e-9 * S**2
    return A + B * T_c + C * T_c**2 + D * T_c**3


def rho_brine(T_c, X):
    """Masse volumique approchée de la saumure (kg/m3) (Sharqawy simplifié)."""
    S = X
    return 1000.0 * (1 + 0.7 * S) - 0.3 * (T_c - 20.0) * (1 + S)


def h_brine(T_c, X):
    """Enthalpie sensible de la saumure (J/kg), réf. 0 °C."""
    return cp_brine(0.5 * T_c, X) * T_c


def solubility(T_c):
    """Solubilité de NaCl (kg/kg), éq. 23 de l'article."""
    return 0.2628 + 62.75e-6 * T_c + 1.08e-6 * T_c**2


# ---------- Thermodynamique NaCl (Pitzer, 25 °C) ----------
_AP, _B0, _B1, _CP = 0.3915, 0.0765, 0.2664, 0.00127


def molality(X):
    return X / (1 - X) / M_NACL


def osmotic_coeff(m):
    s = math.sqrt(m)
    return (1 - _AP * s / (1 + 1.2 * s)
            + m * (_B0 + _B1 * math.exp(-2 * s)) + m * m * _CP)


def ln_gamma(m):
    s = math.sqrt(m)
    f = -_AP * (s / (1 + 1.2 * s) + (2 / 1.2) * math.log(1 + 1.2 * s))
    g = (1 - (1 + 2 * s - 2 * m) * math.exp(-2 * s)) / (4 * m)
    return f + m * (2 * _B0 + 2 * _B1 * g) + 1.5 * m * m * _CP


def ln_aw(X):
    m = molality(X)
    return -2 * m * M_W * osmotic_coeff(m)


def bpe(T_vap_c, X):
    """
    Élévation du point d'ébullition (K) : T_ébull - T_vapeur à la pression de la vapeur.
    Résolution de aw(X) * Psat(Tb) = Psat(Tv).
    """
    if X <= 0:
        return 0.0
    lnaw = ln_aw(X)
    target = math.log(psat(T_vap_c)) - lnaw
    lo, hi = T_vap_c, T_vap_c + 30.0
    for _ in range(34):
        mid = 0.5 * (lo + hi)
        if math.log(psat(mid)) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi) - T_vap_c


def w_sep_article(X, T_c=25.0):
    """Travail minimal de séparation par kg de solution, éq. 34 de l'article (J/kg)."""
    nb = X / M_NACL           # mol NaCl / kg solution
    na = (1 - X) / M_W        # mol eau / kg solution
    xb, xa = nb / (na + nb), na / (na + nb)
    return -(na + nb) * R * (T_c + 273.15) * (xa * math.log(xa) + xb * math.log(xb))


def w_sep_pitzer(X, T_c=25.0):
    """
    Travail minimal rigoureux (J/kg solution) pour obtenir eau pure + NaCl solide
    à partir de la solution (activités de Pitzer à 25 °C).
    """
    T = T_c + 273.15
    nw = (1 - X) / M_W
    ns = X / M_NACL
    m = molality(X)
    msat = molality(0.2641)
    t_w = -nw * R * T * ln_aw(X)
    d_mu = 2 * R * T * (math.log(m) + ln_gamma(m) - math.log(msat) - ln_gamma(msat))
    return t_w - ns * d_mu
