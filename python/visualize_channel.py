#!/usr/bin/env python3
"""
Programa per visualitzar les dades d'un canal específic.
Mostra gràfiques de magnitud i fase vs temps.
"""

import os
import sys

# Comprovar que les dependències estan instal·lades
try:
    import numpy as np
except ImportError:
    print("Error: numpy no està instal·lat.")
    print("Instal·la amb: pip install numpy")
    sys.exit(1)

try:
    import matplotlib.pyplot as plt
except ImportError:
    print("Error: matplotlib no està instal·lat.")
    print("Instal·la amb: pip install matplotlib")
    print("O amb conda: conda install matplotlib")
    sys.exit(1)

def load_channel_data(channel_number):
    """
    Carrega les dades d'un canal específic.
    Retorna temps, magnituds i fases.
    """
    data_file = f'../data/channels/{channel_number}.txt'
    
    if not os.path.exists(data_file):
        raise FileNotFoundError(f"No s'ha trobat el fitxer {data_file}")
    
    times = []
    magnitudes = []
    phases = []
    
    with open(data_file, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 3:
                time = float(parts[0])
                magnitude = float(parts[1])
                phase = float(parts[2])
                times.append(time)
                magnitudes.append(magnitude)
                phases.append(phase)
    
    return np.array(times), np.array(magnitudes), np.array(phases)

def plot_channel(channel_number, times, magnitudes, phases):
    """
    Crea gràfiques per visualitzar magnitud i fase.
    """
    # Crear figura amb dos subplots
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    fig.suptitle(f'Canal {channel_number} - Magnitud i Fase', fontsize=14, fontweight='bold')
    
    # Gràfica de magnitud
    ax1.plot(times, magnitudes, 'b-', linewidth=1.5, label='Magnitud')
    ax1.set_xlabel('Temps', fontsize=11)
    ax1.set_ylabel('Magnitud', fontsize=11)
    ax1.set_title('Magnitud vs Temps', fontsize=12)
    ax1.grid(True, alpha=0.3)
    ax1.legend()
    
    # Gràfica de fase
    ax2.plot(times, phases, 'r-', linewidth=1.5, label='Fase')
    ax2.set_xlabel('Temps', fontsize=11)
    ax2.set_ylabel('Fase', fontsize=11)
    ax2.set_title('Fase vs Temps', fontsize=12)
    ax2.grid(True, alpha=0.3)
    ax2.legend()
    
    plt.tight_layout()
    plt.show()

def main():
    print("=" * 50)
    print("Visualitzador de dades de canals")
    print("=" * 50)
    
    while True:
        try:
            # Demanar número de canal
            channel_input = input("\nIntrodueix el número de canal a visualitzar (0-11) o 'q' per sortir: ").strip()
            
            if channel_input.lower() == 'q':
                print("Sortint...")
                break
            
            channel_number = int(channel_input)
            
            if channel_number < 0 or channel_number > 11:
                print("Error: El número de canal ha de ser entre 0 i 11")
                continue
            
            # Carregar dades
            print(f"\nCarregant dades del canal {channel_number}...")
            times, magnitudes, phases = load_channel_data(channel_number)
            
            print(f"Dades carregades: {len(times)} punts de dades")
            print(f"Rang de temps: {times.min():.6f} a {times.max():.6f}")
            print(f"Rang de magnitud: {magnitudes.min():.6f} a {magnitudes.max():.6f}")
            print(f"Rang de fase: {phases.min():.6f} a {phases.max():.6f}")
            
            # Crear gràfiques
            print("\nGenerant gràfiques...")
            plot_channel(channel_number, times, magnitudes, phases)
            
        except ValueError:
            print("Error: Si us plau, introdueix un número vàlid (0-11) o 'q' per sortir")
        except FileNotFoundError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\n\nSortint...")
            break
        except Exception as e:
            print(f"Error inesperat: {e}")

if __name__ == '__main__':
    main()

