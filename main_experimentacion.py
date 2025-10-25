import cv2
import numpy as np
import random
import time
import os
import pandas as pd
import config as config
from transformaciones import aplicar_caricatura
from funciones_aptitud import evaluar_aptitud_wrapper, calcular_diversidad_poblacion
from operadores_ag import (
    crear_individuo, 
    seleccionar_padres_wrapper, 
    cruce_wrapper, 
    mutar_wrapper
)

def ejecutar_ag(config_ag, imagen_base):
    """
    Ejecuta una única corrida del AG con una configuración dada.
    """
    apt_metodo = config_ag['aptitud']
    sel_metodo = config_ag['seleccion']
    cruce_metodo = config_ag['cruce']
    mut_metodo = config_ag['mutacion']

    poblacion = [crear_individuo() for _ in range(config.TAMANO_POBLACION)]
    
    mejor_aptitud_hist = []
    diversidad_hist = []

    for gen in range(config.NUM_GENERACIONES):
        aptitudes = [evaluar_aptitud_wrapper(ind, apt_metodo) for ind in poblacion]
        
        mejor_apt_gen = np.max(aptitudes)
        mejor_aptitud_hist.append(mejor_apt_gen)
        diversidad_hist.append(calcular_diversidad_poblacion(poblacion))

        padres = seleccionar_padres_wrapper(poblacion, aptitudes, sel_metodo)
        
        nueva_poblacion = []
        for i in range(0, config.TAMANO_POBLACION, 2):
            padre1, padre2 = padres[i], padres[i+1]
            hijo1, hijo2 = cruce_wrapper(padre1, padre2, cruce_metodo)
            hijo1 = mutar_wrapper(hijo1, mut_metodo)
            hijo2 = mutar_wrapper(hijo2, mut_metodo)
            nueva_poblacion.extend([hijo1, hijo2])
            
        poblacion = nueva_poblacion
        
        mejor_individuo_gen_pasada = poblacion[np.argmax(aptitudes)]
        poblacion[0] = mejor_individuo_gen_pasada
        
    aptitudes_finales = [evaluar_aptitud_wrapper(ind, apt_metodo) for ind in poblacion]
    mejor_individuo = poblacion[np.argmax(aptitudes_finales)]
    mejor_aptitud_final = np.max(aptitudes_finales)
    
    imagen_resultado = aplicar_caricatura(imagen_base, mejor_individuo)
    
    return mejor_individuo, mejor_aptitud_final, mejor_aptitud_hist, diversidad_hist, imagen_resultado

def main():
    """
    Bucle principal de experimentación (Paso 6).
    """
    if not os.path.exists(config.CARPETA_RESULTADOS):
        os.makedirs(config.CARPETA_RESULTADOS)
        print(f"Carpeta '{config.CARPETA_RESULTADOS}' creada.")
        
    try:
        imagen_base = cv2.imread(config.IMAGEN_ENTRADA)
        if imagen_base is None: raise FileNotFoundError
        imagen_base = cv2.resize(imagen_base, (300, 300))
    except FileNotFoundError:
        print(f"Error: No se encontró '{config.IMAGEN_ENTRADA}'. Usando placeholder.")
        imagen_base = np.full((300, 300, 3), 128, dtype=np.uint8)

    print("--- Iniciando Entrega 3: Experimentación Sistemática ---")

    resultados_experimentos = []
    id_experimento = 1

    for apt in config.CONFIGURACIONES['funciones_aptitud']:
        for sel in config.CONFIGURACIONES['metodos_seleccion']:
            for cruce in config.CONFIGURACIONES['metodos_cruce']:
                for mut in config.CONFIGURACIONES['metodos_mutacion']:
                    
                    config_actual = {'aptitud': apt, 'seleccion': sel, 'cruce': cruce, 'mutacion': mut}
                    nombre_config = f"apt_{apt}-sel_{sel}-cruce_{cruce}-mut_{mut}"
                    print(f"\nProbando configuración: {nombre_config}")

                    for run in range(1, config.NUM_EJECUCIONES + 1):
                        print(f"  Ejecución {run}/{config.NUM_EJECUCIONES}...")
                        
                        random.seed(int(time.time()) + run) 
                        tiempo_inicio = time.time()
                        
                        mejor_ind, mejor_apt, apt_hist, div_hist, img_res = ejecutar_ag(config_actual, imagen_base)
                        
                        tiempo_total = time.time() - tiempo_inicio

                        nombre_img = f"{nombre_config}-run_{run}.jpg"
                        ruta_img = os.path.join(config.CARPETA_RESULTADOS, nombre_img)
                        cv2.imwrite(ruta_img, img_res)

                        resultados_experimentos.append({
                            'id_experimento': id_experimento,
                            'run': run,
                            'aptitud': apt,
                            'seleccion': sel,
                            'cruce': cruce,
                            'mutacion': mut,
                            'mejor_aptitud_final': mejor_apt,
                            'diversidad_final': div_hist[-1],
                            'tiempo_ejecucion': tiempo_total,
                            'mejor_individuo': str(mejor_ind),
                            'imagen_resultado': nombre_img
                        })
                        id_experimento += 1

    df_resultados = pd.DataFrame(resultados_experimentos)
    df_resultados.to_csv(os.path.join(config.CARPETA_RESULTADOS, 'resultados_completos.csv'), index=False)
    
    print("\n--- ¡Experimentación completada! ---")
    print(f"Resultados guardados en '{config.CARPETA_RESULTADOS}'.")

if __name__ == "__main__":
    main()