import cv2

def aplicar_caricatura(imagen_original, individuo):
    """
    Aplica los parámetros (genes) de un individuo para transformar 
    la imagen en una caricatura.
    """
    # Desempaquetar genes
    intensidad_trazos, canny_low, canny_high, estilo_color, exageracion_sombras = individuo

    # 1. Exagerar sombras (Contraste)
    img_contrastada = cv2.convertScaleAbs(imagen_original, alpha=exageracion_sombras, beta=0)

    # 2. Definir Estilo de Color (Saturación)
    img_hsv = cv2.cvtColor(img_contrastada, cv2.COLOR_BGR2HSV)
    img_hsv[:, :, 1] = img_hsv[:, :, 1] * estilo_color
    img_coloreada = cv2.cvtColor(img_hsv, cv2.COLOR_HSV2BGR)

    # 3. Añadir Trazos (Bordes Canny)
    img_gris = cv2.cvtColor(imagen_original, cv2.COLOR_BGR2GRAY)
    bordes = cv2.Canny(img_gris, int(canny_low), int(canny_high))
    
    trazos = cv2.cvtColor(bordes, cv2.COLOR_GRAY2BGR)
    trazos_inv = cv2.bitwise_not(trazos)
    
    # 4. Mezclar imagen final
    img_final = cv2.addWeighted(img_coloreada, 1.0 - intensidad_trazos, 
                                trazos_inv, intensidad_trazos, 0)
    
    return img_final