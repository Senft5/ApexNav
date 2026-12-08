"""Mie scattering for homogeneous spheres (Bohren & Huffman BHMIE recurrences).

Independent re-implementation in NumPy.  Returns extinction and scattering
efficiencies and the asymmetry parameter g.  Verified in tests/ against the
Rayleigh limit, the large-sphere limit and energy conservation for k=0.
"""
from __future__ import annotations

import math

import numpy as np


def mie_q(x: float, m: complex):
    """Efficiencies for size parameter x = pi d n_med / lambda and relative index m.

    Returns (Q_ext, Q_sca, g).  m = (n + i k)/n_medium with k >= 0.
    """
    if x <= 0:
        raise ValueError("size parameter must be positive")
    m = complex(m)
    if x < 1e-3:  # Rayleigh limit (avoid cancellation)
        a = (m * m - 1) / (m * m + 2)
        q_sca = 8.0 / 3.0 * x ** 4 * abs(a) ** 2
        q_abs = 4.0 * x * a.imag
        return q_abs + q_sca, q_sca, 0.0
    mx = m * x
    nstop = int(x + 4.0 * x ** (1.0 / 3.0) + 2.0)
    nmx = int(max(nstop, abs(mx)) + 16)
    # logarithmic derivative D_n(mx) by downward recurrence
    d = np.zeros(nmx + 1, dtype=complex)
    for n in range(nmx, 0, -1):
        d[n - 1] = n / mx - 1.0 / (d[n] + n / mx)
    psi0, psi1 = math.cos(x), math.sin(x)
    chi0, chi1 = -math.sin(x), math.cos(x)
    xi1 = complex(psi1, -chi1)
    q_sca = 0.0
    q_ext = 0.0
    g_sum = 0.0
    an_prev = bn_prev = 0j
    for n in range(1, nstop + 1):
        psi = (2 * n - 1) / x * psi1 - psi0
        chi = (2 * n - 1) / x * chi1 - chi0
        xi = complex(psi, -chi)
        da = d[n] / m + n / x
        db = d[n] * m + n / x
        an = (da * psi - psi1) / (da * xi - xi1)
        bn = (db * psi - psi1) / (db * xi - xi1)
        q_sca += (2 * n + 1) * (abs(an) ** 2 + abs(bn) ** 2)
        q_ext += (2 * n + 1) * (an + bn).real
        if n > 1:
            g_sum += ((n - 1) * (n + 1) / n) * (an_prev * an.conjugate() + bn_prev * bn.conjugate()).real
        g_sum_term = ((2 * n + 1) / (n * (n + 1))) * (an * bn.conjugate()).real
        g_sum += g_sum_term
        an_prev, bn_prev = an, bn
        psi0, psi1 = psi1, psi
        chi0, chi1 = chi1, chi
        xi1 = complex(psi1, -chi1)
    q_sca *= 2.0 / x ** 2
    q_ext *= 2.0 / x ** 2
    g = (4.0 / (x ** 2 * q_sca)) * g_sum if q_sca > 0 else 0.0
    return q_ext, q_sca, g


def transport_specific_extinction(d_m: float, wavelength_m: float, n_complex: complex,
                                  rho_particle: float, n_medium: float = 1.0) -> float:
    """Transport (diffusion-relevant) mass-specific extinction of one sphere size, m^2/kg.

    e* = 3 (Q_ext - g Q_sca) / (2 rho d): absorption plus the momentum-transfer part
    of scattering, valid for independent scattering by dilute spheres.
    """
    x = math.pi * d_m * n_medium / wavelength_m
    q_ext, q_sca, g = mie_q(x, n_complex / n_medium)
    return 3.0 * (q_ext - g * q_sca) / (2.0 * rho_particle * d_m)


def lognormal_volume_weights(d50_m: float, gsd: float, n: int = 15):
    """Diameters and volume(mass)-fraction weights for a lognormal volume distribution."""
    if gsd <= 1.0 + 1e-9:
        return np.array([d50_m]), np.array([1.0])
    z = np.linspace(-2.5, 2.5, n)
    d = d50_m * np.exp(z * math.log(gsd))
    w = np.exp(-0.5 * z ** 2)
    return d, w / w.sum()


def specific_extinction_spectrum(d50_m, gsd, wavelengths_m, n_complex_array, rho_particle,
                                 n_medium: float = 1.0):
    """Volume-distribution-averaged transport specific extinction e*(lambda), m^2/kg."""
    ds, ws = lognormal_volume_weights(d50_m, gsd)
    out = np.zeros(len(wavelengths_m))
    for i, (lam, nc) in enumerate(zip(wavelengths_m, n_complex_array)):
        out[i] = sum(w * transport_specific_extinction(d, lam, nc, rho_particle, n_medium)
                     for d, w in zip(ds, ws))
    return out
