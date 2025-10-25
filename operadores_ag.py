import random
import numpy as np
import config as config

# --- PASO 1: REPRESENTACIÓN DEL INDIVIDUO ---
def crear_individuo():
    """Crea un individuo (cromosoma) con genes aleatorios."""
    individuo = []
    for i in range(config.NUM_GENES):
        min_val, max_val = config.RANGOS_GENES[i]
        if isinstance(min_val, float):
            gen = random.uniform(min_val, max_val)
        else:
            gen = random.randint(min_val, max_val)
        individuo.append(gen)
    return individuo

# --- PASO 5.1: SELECCIÓN ---
def seleccionar_padres_torneo(poblacion, aptitudes):
    padres = []
    for _ in range(len(poblacion)):
        torneo = random.sample(list(zip(poblacion, aptitudes)), config.TAMANO_TORNEO)
        ganador = sorted(torneo, key=lambda x: x[1], reverse=True)[0]
        padres.append(ganador[0])
    return padres

def seleccionar_padres_ruleta(poblacion, aptitudes):
    aptitud_total = sum(aptitudes)
    if aptitud_total == 0:
        return [random.choice(poblacion) for _ in range(len(poblacion))]
    prob_seleccion = [a / aptitud_total for a in aptitudes]
    padres = random.choices(poblacion, weights=prob_seleccion, k=len(poblacion))
    return padres

def seleccionar_padres_wrapper(poblacion, aptitudes, metodo):
    if metodo == 'torneo':
        return seleccionar_padres_torneo(poblacion, aptitudes)
    elif metodo == 'ruleta':
        return seleccionar_padres_ruleta(poblacion, aptitudes)
    raise ValueError(f"Método de selección '{metodo}' no reconocido.")

# --- PASO 5.2: CRUCE ---
def cruce_un_punto(padre1, padre2):
    if random.random() < config.TASA_CRUCE:
        punto = random.randint(1, config.NUM_GENES - 1)
        return padre1[:punto] + padre2[punto:], padre2[:punto] + padre1[punto:]
    return padre1, padre2

def cruce_dos_puntos(padre1, padre2):
    if random.random() < config.TASA_CRUCE:
        p1, p2 = sorted(random.sample(range(1, config.NUM_GENES), 2))
        return padre1[:p1] + padre2[p1:p2] + padre1[p2:], padre2[:p1] + padre1[p1:p2] + padre2[p2:]
    return padre1, padre2

def cruce_uniforme(padre1, padre2):
    if random.random() < config.TASA_CRUCE:
        hijo1, hijo2 = [], []
        for i in range(config.NUM_GENES):
            if random.random() < 0.5:
                hijo1.append(padre1[i]); hijo2.append(padre2[i])
            else:
                hijo1.append(padre2[i]); hijo2.append(padre1[i])
        return hijo1, hijo2
    return padre1, padre2

def cruce_wrapper(padre1, padre2, metodo):
    if metodo == 'un_punto':
        return cruce_un_punto(padre1, padre2)
    elif metodo == 'dos_puntos':
        return cruce_dos_puntos(padre1, padre2)
    elif metodo == 'uniforme':
        return cruce_uniforme(padre1, padre2)
    raise ValueError(f"Método de cruce '{metodo}' no reconocido.")

# --- PASO 5.3: MUTACIÓN ---
def mutar_gaussiana(individuo):
    individuo_mutado = list(individuo)
    for i in range(config.NUM_GENES):
        if random.random() < config.TASA_MUTACION:
            min_val, max_val = config.RANGOS_GENES[i]
            cambio = random.gauss(0, 0.1 * (max_val - min_val))
            nuevo_gen = individuo_mutado[i] + cambio
            if isinstance(min_val, float):
                nuevo_gen = np.clip(nuevo_gen, min_val, max_val)
            else:
                nuevo_gen = int(np.clip(nuevo_gen, min_val, max_val))
            individuo_mutado[i] = nuevo_gen
    return individuo_mutado

def mutar_reinicio(individuo):
    individuo_mutado = list(individuo)
    for i in range(config.NUM_GENES):
        if random.random() < config.TASA_MUTACION:
            min_val, max_val = config.RANGOS_GENES[i]
            if isinstance(min_val, float):
                nuevo_gen = random.uniform(min_val, max_val)
            else:
                nuevo_gen = random.randint(min_val, max_val)
            individuo_mutado[i] = nuevo_gen
    return individuo_mutado

def mutar_wrapper(individuo, metodo):
    if metodo == 'gaussiana':
        return mutar_gaussiana(individuo)
    elif metodo == 'reinicio':
        return mutar_reinicio(individuo)
    raise ValueError(f"Método de mutación '{metodo}' no reconocido.")