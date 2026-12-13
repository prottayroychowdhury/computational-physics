
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from leapfrog import integrate

try:
    from numba import njit
except ImportError:
    njit = None

pi = np.pi
GM = 4*pi**2
v_circ = 2*pi
vz0 = 0.6

dt = 1e-4
T = 200
N = int(T/dt)

cache_dir = Path("orbit_data")
cache_dir.mkdir(exist_ok=True)


def acceleration(r, Omega2):
    x, y, z = r
    R = np.linalg.norm(r)

    gravity = -GM*r/R**3
    perturbation = -2*Omega2*np.array([x, y, -2*z])

    return gravity + perturbation


# Fast version of the same leapfrog (velocity Verlet) algorithm
if njit is not None:
    @njit
    def fast_orbit(vx0, Omega2, N, dt):
        r = np.empty((N+1, 3))
        v = np.empty((N+1, 3))

        r[0, :] = np.array([1.0, 0.0, 0.0])
        v[0, :] = np.array([vx0, 2*pi, 0.6])

        for i in range(N):
            x, y, z = r[i]
            vx, vy, vz = v[i]

            R3 = (x*x + y*y + z*z)**1.5
            ax = -GM*x/R3 - 2*Omega2*x
            ay = -GM*y/R3 - 2*Omega2*y
            az = -GM*z/R3 + 4*Omega2*z

            vxh = vx + ax*dt/2
            vyh = vy + ay*dt/2
            vzh = vz + az*dt/2

            xn = x + vxh*dt
            yn = y + vyh*dt
            zn = z + vzh*dt

            R3 = (xn*xn + yn*yn + zn*zn)**1.5
            ax = -GM*xn/R3 - 2*Omega2*xn
            ay = -GM*yn/R3 - 2*Omega2*yn
            az = -GM*zn/R3 + 4*Omega2*zn

            r[i, :] = x, y, z
            r[i+1, :] = xn, yn, zn
            v[i+1, :] = (
                vxh + ax*dt/2,
                vyh + ay*dt/2,
                vzh + az*dt/2
            )

        return r, v


def orbit(vx0, Omega2):
    # Reuse saved trajectories when parameters are unchanged
    filename = cache_dir / f"orbit_{vx0:g}_{Omega2:g}.npz"
    params = np.array([vx0, Omega2, dt, T, GM, v_circ, vz0])

    if filename.exists():
        with np.load(filename) as data:
            if np.array_equal(data["params"], params):
                return data["t"], data["r"], data["v"]

    r0 = np.array([1.0, 0.0, 0.0])
    v0 = np.array([vx0, v_circ, vz0])

    if njit is not None:
        r, v = fast_orbit(vx0, Omega2, N, dt)
        t = np.arange(N+1)*dt
    else:
        t, r, v = integrate(
            lambda r: acceleration(r, Omega2),
            r0, v0, N, dt
        )

    np.savez(filename, params=params, t=t, r=r, v=v)
    return t, r, v


# Part (a): Position-space and velocity-space orbits
def plot_orbit(r, v, vx0, Omega2):
    fig, ax = plt.subplots(1, 2, figsize=(12, 5))

    stride = 10  # Downsample plots, not integration

    ax[0].plot(r[::stride, 0], r[::stride, 2], lw=0.5)
    ax[0].set(
        xlabel="x (AU)",
        ylabel="z (AU)",
        title=fr"Position-space orbit ($\Omega^2={Omega2}$)"
    )

    ax[1].plot(v[::stride, 0], v[::stride, 2], lw=0.5)
    ax[1].set(
        xlabel=r"$v_x$ (AU/yr)",
        ylabel=r"$v_z$ (AU/yr)",
        title=fr"Velocity-space orbit ($\Omega^2={Omega2}$)"
    )

    fig.suptitle(fr"Phase space diagrams for the given Hamiltonian $(v_{{x,0}}={vx0})$")
    plt.tight_layout()
    plt.show()


# Part (b): Surface of section, z = 0 and vz > 0
def surface_of_section(t, r, v):
    z = r[:, 2]

    indices = np.where(
        (z[:-1] < 0) & (z[1:] >= 0)
    )[0]

    # Interpolate the crossing time
    f = -z[indices] / (z[indices+1] - z[indices])
    t_cross = t[indices] + f*dt

    # Interpolate positions and velocities to crossing times
    r_cross = (
        r[indices]
        + f[:, None]*(r[indices+1] - r[indices])
    )

    v_cross = (
        v[indices]
        + f[:, None]*(v[indices+1] - v[indices])
    )

    mask = v_cross[:, 2] > 0
    r_cross = r_cross[mask]
    v_cross = v_cross[mask]

    x, y = r_cross[:, 0], r_cross[:, 1]
    vx, vy = v_cross[:, 0], v_cross[:, 1]

    rho = np.hypot(x, y)
    v_rho = (x*vx + y*vy)/rho

    return rho, v_rho


def plot_sections(vx_values, Omega2):
    plt.figure(figsize=(8, 6))

    for vx0 in vx_values:
        t, r, v = orbit(vx0, Omega2)
        rho, v_rho = surface_of_section(t, r, v)

        plt.scatter(
            rho, v_rho,
            s=3,
            label=fr"$v_{{x,0}}={vx0}$"
        )

    plt.xlabel(r"$\rho_{\rm surf}$ (AU)")
    plt.ylabel(r"$v_{\rho,\rm surf}$ (AU/yr)")
    plt.title(fr"Surface of section ($\Omega^2={Omega2}$)")
    plt.legend()
    plt.tight_layout()
    plt.show()


def main():
    vx_values = [0.0, 0.5, 1.0, 1.5, 2.0]

    for Omega2 in [0.0, 0.5]:

        # Part (a)
        t, r, v = orbit(1.0, Omega2)
        plot_orbit(r, v, 1.0, Omega2)

        # Part (b): Reuses cached trajectories
        plot_sections(vx_values, Omega2)


if __name__ == "__main__":
    main()
