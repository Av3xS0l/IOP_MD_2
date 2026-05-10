import numpy as np
import matplotlib.pyplot as plt

# Datu ievade
gadi = np.concatenate(([1995], np.arange(1997, 2027)))
dati = np.array([2.3,1.8,1.9,2.4,2.0,1.8,1.9,1.9,1.9,1.8,1.7,1.7,2.1,3.6,2.9,2.0,1.8,2.0,2.2,2.6,2.8,2.8,2.8,2.9,3.3,3.2,3.4,3.2,3.2,3.2])
print(min(dati), max(dati))

# Bāzes dati
plt.plot(gadi[:-1], dati, 'o')
plt.ylabel("Izdevumi no IKP, %")
plt.xlabel("Gads")
plt.title("Izdevumi valsts pabalstiem attiecībā pret iekšzemes kopproduktu")
plt.savefig('fig1.png')
plt.clf()

# Slīdošais vidējais
def slid_vid(rinda: np.ndarray, k: int):
    out = np.zeros((3,rinda.size-(k-1)))
    for i in np.arange(k, rinda.size):
        out[0, i-k] = gadi[i]
        out[1, i-k] = np.sum(rinda[i-k:i])/k
        out[2, i-k] = (rinda[i-k]-out[1,i-k])**2
    out[0, rinda.size-k] = gadi[-1]
    out[1, rinda.size-k] = np.sum(rinda[rinda.size-k-1:-1])/k
    out[2, rinda.size-k] = np.sqrt(np.sum(out[2,:-1])/(out.shape[1]-1))

    return out
        
for i in range(2, 5):
    plt.plot(gadi[:-1], dati)
    res = slid_vid(dati, i)
    plt.plot(res[0,:], res[1,:])
    plt.ylabel("Izdevumi no IKP, %")
    plt.xlabel("Gads")
    plt.title(f"Slīdošā vidējā prognoze ar k = {i}")
    plt.savefig(f'slv{i}.png')
    print(f"------\nSlīdošā līnija [{i}]:\t{res[1,-1]}\nErr:\t{res[2,-1]}")
    plt.clf()

# Svvērtā slīdošā līnija
def s_slid_vid(rinda: np.ndarray, svari: tuple, k: int = 3):
    out = np.zeros((3,rinda.size-(k-1)))
    for i in np.arange(k, rinda.size):
        out[0, i-k] = gadi[i]
        summa = 0
        for j, item in enumerate(rinda[i-k:i]):
            summa = summa + item*svari[j]
        out[1, i-k] = summa
        out[2, i-k] = (rinda[i-k]-out[1,i-k])**2
    out[0, rinda.size-k] = gadi[-1]
    summa = 0
    for j, item in enumerate(rinda[rinda.size-k-1:-1]):
        summa = summa + item*svari[j]
    out[1, rinda.size-k] = summa
    out[2, rinda.size-k] = np.sqrt(np.sum(out[2,:-1])/(out.shape[1]-1))
    return out

svari = (
    (0.05, 0.2, 0.75),
    (0.05, 0.15, 0.8),
    (0.1, 0.3, 0.6)
)
for i in range(3):
    plt.plot(gadi[:-1], dati)
    res = s_slid_vid(dati, svari[i])
    plt.plot(res[0,:], res[1,:])
    plt.ylabel("Izdevumi no IKP, %")
    plt.xlabel("Gads")
    plt.title(f"Svērtā slīdošā vidējā prognoze ar k = 3\npie svariem {svari[i]}")
    plt.savefig(f'sslv{i}.png')
    print(f"------\nSvērtā slīdošā līnija [{svari[i]}]:\t{res[1,-1]}\nErr:\t{res[2,-1]}")
    plt.clf()


# eksponenciālā nogludināšna
def eksp_n(rinda: np.ndarray, a):
    out = np.zeros((3,rinda.size+1))
    print(out.shape[1], rinda.size)
    out[0, 0] = gadi[0]
    out[1, 0] = rinda[0]
    for i in np.arange(1, out.shape[1]-1):
        out[0, i] = gadi[i]
        out[1, i] = a*rinda[i-1]+(1-a)*out[1,i-1]
        out[2, i] = (rinda[i]-out[1,i])**2
    out[0, -1] = gadi[-1]
    out[1, -1] = a*rinda[-2]+(1-a)*out[1,-2]
    out[2, -1] = np.sqrt(np.sum(out[2,1:-1])/(out.shape[1]-2))
    return out

alpha = (0.1, 0.5, 0.7)

for i in range(3):
    plt.plot(gadi[:-1], dati)
    res = eksp_n(dati, alpha[i])
    plt.plot(res[0,:], res[1,:])
    plt.ylabel("Izdevumi no IKP, %")
    plt.xlabel("Gads")
    plt.title(f"eksponenciālā nogludināšna ar α = {alpha[i]}")
    plt.savefig(f'expn{i}.png')
    print(f"------\nEksp. nogludināšana [{alpha[i]}]:\t{res[1,-1]}\nErr:\t{res[2,-1]}")
    plt.clf()