"""Viscous-sintering screening model for amorphous-silica particle networks.

Early-stage Frenkel scaling for linear shrinkage of a network of particles of
diameter d by viscous flow:      d(eps)/dt = 3 * gamma / (4 * eta(T) * d)
(eps = fractional linear shrinkage, gamma = surface energy, eta = viscosity).
Valid only for small shrinkage (< ~5 %); it ignores crystallisation, particle-size
distributions (fines sinter first) and constraint by non-sintering inclusions.

eta(T) = eta_ref * exp[(E/R) (1/T - 1/T_ref)].  eta_ref is NOT taken from bulk fused
silica: nano-silica with surface hydroxyls, water vapour and impurities sinters orders
of magnitude faster.  eta_ref must be calibrated from a measured shrinkage (see
calibrate_eta) and the activation energy is an explicit range (assumption).
"""
from __future__ import annotations

import math

R_GAS = 8.314462618
GAMMA_SILICA = 0.3  # J/m2, surface energy of silica glass (typical literature value)


def eta(T, eta_ref, T_ref, E_J_mol):
    return eta_ref * math.exp(E_J_mol / R_GAS * (1.0 / T - 1.0 / T_ref))


def shrinkage(T, hours, d_m, eta_ref, T_ref, E_J_mol, gamma=GAMMA_SILICA):
    """Fractional linear shrinkage after isothermal hold (early-stage Frenkel)."""
    return 3.0 * gamma * hours * 3600.0 / (4.0 * eta(T, eta_ref, T_ref, E_J_mol) * d_m)


def calibrate_eta(eps_measured, T, hours, d_m, gamma=GAMMA_SILICA):
    """Effective viscosity implied by a measured linear shrinkage at (T, hours, d)."""
    return 3.0 * gamma * hours * 3600.0 / (4.0 * eps_measured * d_m)


def temperature_for_shrinkage(eps_limit, hours, d_m, eta_ref, T_ref, E_J_mol, gamma=GAMMA_SILICA):
    """Temperature (K) at which the hold produces eps_limit."""
    eta_needed = 3.0 * gamma * hours * 3600.0 / (4.0 * eps_limit * d_m)
    inv_T = 1.0 / T_ref + R_GAS / E_J_mol * math.log(eta_needed / eta_ref)
    return 1.0 / inv_T
