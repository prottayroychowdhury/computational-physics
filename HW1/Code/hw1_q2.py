import numpy as np
import matplotlib.pyplot as plt

c = 3.00e8
rest_T = 2.2e-6
naive_dist = rest_T * c
atmh = 1e3
solar = 1.5e11

def gamma(beta):
    return 1/np.sqrt(1-beta**2)

def beta_g(gamma):
    inv2 = (1/gamma)**2
    return np.sqrt(1-inv2)

def distance(beta):
    gam = gamma(beta)
    return gam*rest_T*beta*c

def distance_g(gamma): 
    bet = beta_g(gamma)
    return gamma*rest_T*bet*c

def distance_bd(bd): 
    gam = 1/np.sqrt((2-bd)*bd)
    return (1-bd)* gam * rest_T * c

def plot1(ax):
    beta = np.linspace(0,0.99,100)
    dist = distance(beta)
    ax.plot(beta, dist, 'g-', label = 'relativistic prediction')
    ax.set_xlabel('Dimensionless speed β = v/c')
    ax.set_ylabel('distance (m)')
    ax.set_title('Figure 1' )
    ax.axhline(atmh, color = 'gray', linestyle = '--', label = 'atomospheric height scale')
    ax.axhline(naive_dist, color = 'blue', linestyle = '--', label = 'naive nonrelativistic limit')
    ax.legend(fontsize = 6)

def plot2(ax):
    beta = np.linspace(0,0.99,100)
    gamm = gamma(beta)
    dist = distance(beta)
    ax.plot(gamm, dist, 'g-', label = 'relativistic prediction')
    ax.set_xlabel('Lorentz factor γ')
    ax.set_ylabel('distance (m)')
    ax.set_title('Figure 2' )
    ax.axhline(atmh, color = 'gray', linestyle = '--', label = 'atomospheric height scale')
    ax.axhline(naive_dist, color = 'blue', linestyle = '--', label = 'naive nonrelativistic limit')
    ax.legend(fontsize = 6)

def plot3(ax):
    beta_diff = np.logspace(-20, 0, 1000)
    dist = distance_bd(beta_diff)
    ax.plot(beta_diff, dist, 'g-', label = 'relativistic prediction')
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xlabel('1-β')
    ax.set_ylabel('distance (m)')
    ax.set_title('Figure 3' )
    ax.axhline(solar, color = 'red', linestyle = '--', label = 'solar distance')
    ax.axhline(naive_dist, color = 'blue', linestyle = '--', label = 'naive nonrelativistic limit')
    ax.legend(fontsize = 6)

def plot4(ax):
    gamma = np.logspace(0, 10, 500)
    dist = distance_g(gamma)
    ax.plot(gamma, dist, 'g-', label = 'relativistic prediction')
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xlabel('Lorentz factor γ')
    ax.set_ylabel('distance (m)')
    ax.set_title('Figure 4' )
    ax.axhline(solar, color = 'red', linestyle = '--', label = 'solar distance')
    ax.axhline(naive_dist, color = 'blue', linestyle = '--', label = 'naive nonrelativistic limit')
    ax.legend(fontsize = 6)
    
def main():
    fig, ax = plt.subplots(2,2)
    
    plot1(ax[0,0])
    plot2(ax[0,1])
    plot3(ax[1,0])
    plot4(ax[1,1])
    fig.suptitle('Mean lifetime distance travelled by muons')
    fig.tight_layout()
    plt.show()
    
    plot5()
    
main()