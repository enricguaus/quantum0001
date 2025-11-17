#!/usr/bin/env python3
"""
Programa per fer merge de dades de magnitud i fase per canal.
Genera 12 fitxers (0.txt a 11.txt) amb temps, mòdul i fase.
"""

import os

def parse_line(line):
    """
    Analitza una línia del fitxer i retorna el canal i les parelles (temps, valor).
    
    Format esperat: "canal temps1 valor1 temps2 valor2 ..."
    """
    parts = line.strip().split()
    if len(parts) < 3:
        return None, []
    
    channel = int(parts[0])
    data = []
    
    # Les parelles comencen des de l'índex 1
    for i in range(1, len(parts), 2):
        if i + 1 < len(parts):
            time = float(parts[i])
            value = float(parts[i + 1])
            data.append((time, value))
    
    return channel, data

def merge_channel_data(magnitudes_data, phases_data):
    """
    Fa merge de les dades de magnitud i fase per temps.
    Retorna una llista de tuples (temps, magnitud, fase).
    """
    # Crear diccionaris per temps per accés ràpid
    mag_dict = {time: mag for time, mag in magnitudes_data}
    phase_dict = {time: phase for time, phase in phases_data}
    
    # Obtenir tots els temps únics i ordenar-los
    all_times = sorted(set(mag_dict.keys()) | set(phase_dict.keys()))
    
    merged = []
    for time in all_times:
        mag = mag_dict.get(time, None)
        phase = phase_dict.get(time, None)
        
        # Només afegir si tenim ambdues dades
        if mag is not None and phase is not None:
            merged.append((time, mag, phase))
    
    return merged

def main():
    # Rutes als fitxers (des de la carpeta python, pujem un nivell)
    magnitudes_file = '../data/magnitudes_12.txt'
    phases_file = '../data/phases_12.txt'
    output_dir = '../data/channels'
    
    # Crear directori de sortida si no existeix
    os.makedirs(output_dir, exist_ok=True)
    
    # Llegir dades de magnituds
    print("Llegint fitxer de magnituds...")
    magnitudes_by_channel = {}
    with open(magnitudes_file, 'r') as f:
        for line in f:
            channel, data = parse_line(line)
            if channel is not None:
                magnitudes_by_channel[channel] = data
    
    # Llegir dades de fases
    print("Llegint fitxer de fases...")
    phases_by_channel = {}
    with open(phases_file, 'r') as f:
        for line in f:
            channel, data = parse_line(line)
            if channel is not None:
                phases_by_channel[channel] = data
    
    # Processar cada canal
    print("Processant canals...")
    for channel in range(12):
        if channel not in magnitudes_by_channel:
            print(f"  Advertència: No s'han trobat dades de magnitud per al canal {channel}")
            continue
        if channel not in phases_by_channel:
            print(f"  Advertència: No s'han trobat dades de fase per al canal {channel}")
            continue
        
        # Fer merge de les dades
        merged_data = merge_channel_data(
            magnitudes_by_channel[channel],
            phases_by_channel[channel]
        )
        
        # Escriure fitxer de sortida
        output_file = os.path.join(output_dir, f'{channel}.txt')
        with open(output_file, 'w') as f:
            for time, magnitude, phase in merged_data:
                f.write(f'{time} {magnitude} {phase}\n')
        
        print(f"  Canal {channel}: {len(merged_data)} punts de dades escrits a {output_file}")
    
    print("Processament completat!")

if __name__ == '__main__':
    main()

