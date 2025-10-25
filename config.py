import os
# --- Configuración General del AG ---
TAMANO_POBLACION = 20
NUM_GENERACIONES = 50
TASA_MUTACION = 0.1
TASA_CRUCE = 0.8
TAMANO_TORNEO = 3

# --- Configuración de Genes (Parámetros de Caricatura) ---
# [intensidad_trazos, canny_low, canny_high, estilo_color, exageracion_sombras]
RANGOS_GENES = [
    (0.0, 1.0),   # 0: Intensidad de trazos (mezcla)
    (50, 150),    # 1: Umbral bajo de Canny
    (150, 250),   # 2: Umbral alto de Canny
    (0.0, 1.0),   # 3: Estilo de color (0=gris, 1=original)
    (0.7, 1.3)    # 4: Exageración de sombras (contraste)
]
NUM_GENES = len(RANGOS_GENES)

# --- Configuración de Experimentación (Paso 6) ---
CONFIGURACIONES = {
    'funciones_aptitud': ['exagerada', 'equilibrada', 'sutil'],
    'metodos_seleccion': ['torneo', 'ruleta'],
    'metodos_cruce': ['un_punto', 'dos_puntos', 'uniforme'],
    'metodos_mutacion': ['gaussiana', 'reinicio']
}

# Número de ejecuciones por combinación
NUM_EJECUCIONES = 10 

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Carpeta para guardar resultados
CARPETA_RESULTADOS = os.path.join(BASE_DIR, 'resultados_entrega3')

# Imagen de entrada (¡MODIFICADO!)
# Usa os.path.join para crear la ruta completa
IMAGEN_ENTRADA = os.path.join(BASE_DIR, 'rostro.jpg')