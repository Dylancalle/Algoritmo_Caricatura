import numpy as np
import config as config

# --- PASO 4: FUNCIONES DE APTITUD ---

def aptitud_exagerada(individuo):
    """
    Caricatura exagerada: Maximiza trazos y desaturación.
    """
    intensidad_trazos = individuo[0]
    estilo_color = individuo[3] # 0 es desaturado, 1 es color
    
    # Maximizar trazos (gen 0) y minimizar color (maximizar 1 - gen 3)
    aptitud = (intensidad_trazos * 10) + ((1.0 - estilo_color) * 10)
    return aptitud

def aptitud_equilibrada(individuo):
    """
    Caricatura equilibrada: Balancea todos los parámetros.
    """
    f_trazos = individuo[0] * 5
    
    rango_canny = (individuo[2] - individuo[1]) / (config.RANGOS_GENES[2][1] - config.RANGOS_GENES[1][0])
    f_canny_detalle = rango_canny * 3
    
    f_color = (1.0 - individuo[3]) * 5 # Prefiere un poco desaturado
    
    f_sombras = (1.0 - abs(individuo[4] - 1.2)) * 2 # Prefiere contraste alto (1.2)
    
    return f_trazos + f_canny_detalle + f_color + f_sombras

def aptitud_sutil(individuo):
    """
    Caricatura sutil: Busca valores intermedios.
    """
    # Buscar intensidad de trazos media (ej. 0.3)
    f_trazos = (1.0 - abs(individuo[0] - 0.3)) * 10
    
    # Buscar color casi realista (ej. 0.8)
    f_color = (1.0 - abs(individuo[3] - 0.8)) * 10
    
    return f_trazos + f_color

def evaluar_aptitud_wrapper(individuo, metodo):
    """Llama a la función de aptitud seleccionada."""
    if metodo == 'exagerada':
        return aptitud_exagerada(individuo)
    elif metodo == 'equilibrada':
        return aptitud_equilibrada(individuo)
    elif metodo == 'sutil':
        return aptitud_sutil(individuo)
    raise ValueError(f"Método de aptitud '{metodo}' no reconocido.")

# --- PASO 7: MÉTRICAS DE EVALUACIÓN ---

def calcular_diversidad_poblacion(poblacion):
    """Calcula la desviación estándar promedio de cada gen normalizado."""
    if not poblacion:
        return 0
    
    poblacion_np = np.array(poblacion)
    min_vals = np.array([r[0] for r in config.RANGOS_GENES])
    max_vals = np.array([r[1] for r in config.RANGOS_GENES])
    rangos = max_vals - min_vals
    rangos[rangos == 0] = 1 
    
    poblacion_normalizada = (poblacion_np - min_vals) / rangos
    std_dev_genes = np.std(poblacion_normalizada, axis=0)
    
    return np.mean(std_dev_genes)