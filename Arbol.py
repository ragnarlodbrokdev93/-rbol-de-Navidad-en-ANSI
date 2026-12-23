import os
import random
import subprocess
import sys
import time
from typing import Any
# Configuracion general
ARCHIVO_AUDIO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "navidad.mp3")
ALTO = 30 # Altura del árbol en filas de caracteres
ANCHO = 90  # Anchura total del lienzo en columnas

# Activa los colores ANSI en Windows si es necsario
if os.name == 'nt':
    os.system('')    
def color_rgb(r,g,b, texto):
  """Aplica color TrueColor (RGB) a un texto mediante códigos de escape de ANSI."""
  return f"\033[38;2;{r};{g};{b}m{texto}\033[0m"
def dibujar_esfera_3d(lienzo, cx, cy, radio_x, radio_y, color_base):
    r0, g0, b0 = color_base
    for dy in range(-radio_y, radio_y +1):
        for dx in range(-radio_x, radio_x + 1):
            dist = (dx / radio_x) ** 2 + (dy / radio_y) ** 2
            if dist <= 1.0:
                y, x = int(cy + dy), int(cx + dx)
                if 0 <= y < len(lienzo) and 0 <= x < ANCHO:
                    luz = max(0.35, min(1.35, 1.0 - (dist * 0.45) - (dx / (radio_x * 3.5))))
                    r = min(255, int(r0 * luz))
                    g = min(255, int(g0 * luz))
                    b = min(255, int(b0* luz))
                    caracter = "\u25cf" if dist < 0.85 else "\u2022"
                    lienzo[y] [x] = color_rgb(r, g, b, caracter) # Aplica el rederizado 3D al color y dibuja la esfera        
def dibujar_regalo(lienzo, x_inicio, y_inicio, ancho, alto, color_caja, color_lazo):
    """Dibuja una caja de regalo definida con bordes, relleno sólido, sombra 3D y lazo grueso"""
    r0, g0, b0 = color_caja
    rl, gl, bl = color_lazo
    centro_x = x_inicio + ancho // 2
   # Lazo Superior con volumen 
    if 0 <= y_inicio -1 < len(lienzo):
         for dx in (-2, 3):
             if 0 <= centro_x + dx < ANCHO:
                 char_mono = "\u2588" if dx == 0 else("\u2593" if abs(dx)== 1 else "\u2592")
                 lienzo[y_inicio - 1] [centro_x + dx] = color_rgb(rl, gl, bl, char_mono)
                 
                 
    for dy in range(alto):
        for dx in range(ancho):
            y, x = y_inicio + dy, x_inicio + dx
            if 0 <= y < len(lienzo) and 0 <= x < ANCHO:
                # Sombreado 3D: más luz arriba a la izquierda, sombra abajo a la derecha
                luz = 1.25 - (dx / max(1, ancho)) * 0.45 - (dy /max(1, alto)) * 0.35
                # Lazo grueso (2 columnas en el centro y fila central)
                if dx in (ancho // 2 - 1, ancho // 2) or dy == alto // 2:
                    r = min(255, int(rl* luz))
                    g = min(255, int(gl * luz))
                    b = min(255, int(bl * luz))
                    lienzo[y] [x] = color_rgb(r, g, b, "\u2588")
                else:
                     r = min(255, int(r0 * luz))
                     g = min (255, int(g0 * luz))
                     b = min (255, int(b0 * luz))
                    # Relleno denso en el centro y texturizado en los bordes
                char_mono= "\u2593" if 0 < dx < ancho - 1 and 0 < dy < alto - 1 else "\u2592"
                lienzo[y] [x] = color_rgb(r, g, b, char_mono)
        
COPOS_NIEVE =  [
                     (random.randint(0, ANCHO -1),random.randint(0, ALTO + 7), random.choice([1, 2]))
                     for _ in range(90)
 ]                  
def renderizar_fotograma (paso):
    """Construye la matriz de caracteres con relleno denso y sombreado 3D"""
     
    lienzo = [[" " for _ in range(ANCHO)] for _ in range(ALTO + 8)]
    for x_copo, y_ini, vel in COPOS_NIEVE:
        y_actual = (y_ini + paso * vel) % (ALTO + 8)
        x_actual = (x_copo + (paso//3) % 2) % ANCHO
        lienzo[y_actual] [x_actual] = color_rgb(200, 220, 255, "*")
    
    centro = ANCHO // 2
    # Follaje del árbol (crece progresivamente hacia abajo en los primeros pasos)
    filas = min (ALTO - 2, paso * 6)
    for i in range (filas):
        y = i + 4
        # Crear escalones de ramas cada 6 filas para darle forma natural de pino
        escalon = (i % 6) * 0.65
        radio = int((i / ALTO) * (ANCHO // 2 - 13) + escalon)
        for x in range(centro - radio, centro + radio + 1):
            pos_rel = (x - centro)  / max(1, radio)
            profundidad_rama = 0.75 + (i % 5) * 0.09
            luz_3d = (1.15 - pos_rel * 0.35) * profundidad_rama
            verde = min(245, max(45, int(145 * luz_3d + random.randint(-15, 15))))
            rojo = min (60, int(18 * luz_3d))
            azul = min(80, int(35 * luz_3d))
            char = "\u2592" if abs(pos_rel) > 0.85 else "\u2593"
            lienzo[y] [x] = color_rgb(rojo, verde, azul, char)
           
         # Suelo nevado denso con volumen y brillo (aparece a partir del paso 3)
    if paso >= 3:
       for dy in range(-1, 5):
           ancho_nieve = 36 - abs(dy) * 4
           for x in range(centro - ancho_nieve, centro + ancho_nieve + 1):
               sombra_nieve = 1.0 - (abs(dy) * 0.12) - (abs(x -centro) / max(1, ancho_nieve)) * 0.2
               r_n = min(255, int(215 * sombra_nieve))
               g_n = min(255, int(230 * sombra_nieve))
               b_n = min(255, int(255 * sombra_nieve))
               char_bn = "\u2593" if abs(dy) <= 1 else "\u2592"
               lienzo[ALTO + 2 + dy] [x] = color_rgb(r_n, g_n, b_n, char_bn)
               
        # Estrella dorada rellena con brillo 3D (aparece en el paso 4)
    if paso >= 4:
        estrella_rellena = [
            (0,"      #     "),
            (1,"     ###    "),
            (2, "###########"),
            (3, "  #######  "),
            (4,"   #######  "),
            (5," ###    ### "),
            (6," ##      ## ")
        ]
        for dy, fila_est in estrella_rellena:
            inicio_x = centro - len(fila_est) // 2
            for dx, ch in enumerate(fila_est):
                if ch != " ":
                    es_centro = ch == "#"
                    char_final = "\u2588" if es_centro else ch
                    col = (255, 240, 110) if es_centro else (245, 190, 30)
                    lienzo[dy] [inicio_x + dx] = color_rgb(*col, char_final)
                                                                            
     # Girnaldas rojas gruesas y con volumen 3D (paso 5)
    if paso >= 5:
        for i in range(4, ALTO -3):
            y = i + 4
            radio = int (((i / ALTO) * (ANCHO // 2 - 13)))
            if radio > 2:
                seno = __import__("math").sin(i * 0.45)
                x_g = int(centro + radio * 0.85 * seno)
                for dx in (-1, 0, 1):
                    if 0 <= x_g + dx < ANCHO:
                        if dx == 0:
                            lienzo[y] [x_g + dx] = color_rgb(255, 70, 70, "\u2588")
                        else:
                            lienzo[y][x_g + dx] = color_rgb(185, 25, 25, "\u2593")
                            
    # Esferas 3D multicolores sobre las ramas (aparecen a apartir del paso 6)   
    if paso >= 6:
       esferas = [
           (centro - 2, 8, 2, 1, (220, 50, 50)),     # Roja arriba
           (centro + 4, 9, 2, 1, (240, 190, 40)),    # Dorada
           (centro - 6, 13, 2, 1, (60, 140, 240)),   # Azul
           (centro + 1, 14, 2, 1, (230, 110, 170)),  # Rosa
           (centro + 8, 16, 2, 1, (220, 50, 50)),    # Roja
           (centro - 10, 19, 2, 1, (240, 190, 40)),  # Dorada
           (centro - 2, 20, 2, 1, (60, 140, 240 )),  # Azul
           (centro + 6, 22, 2, 1, (230, 110, 170)),  # Rosa
           (centro - 13, 25, 3, 2, (220, 50, 50)),   # Roja grande abajo
           (centro - 4, 26, 3, 2, (240, 190, 40)),   # Dorada grande
           (centro + 5, 27, 3, 2, (60, 140, 240)),   # Azul grande
           (centro + 13, 28, 3, 2, (230, 110, 170)), # Rosa grande
        
        ]
       for ex, ey, rx, ry, col in esferas:
            dibujar_esfera_3d(lienzo, ex, ey, rx, ry, col) 
        
                 
    # Regalos en la base (aparecen de forma escalonada entre los pasos 5 y 7)
    if paso >= 7:
        y_suelo= ALTO + 1
        lazo_dorado = (255, 215, 50)
        lazo_blanco = (240, 240, 255)
        dibujar_regalo(lienzo, centro - 28, y_suelo, 9, 4,(130, 60, 200), lazo_dorado) # Morado izq
        dibujar_regalo(lienzo, centro - 17, y_suelo + 1, 11, 4, (45, 160, 75), lazo_dorado) # Verde
        dibujar_regalo(lienzo, centro - 4, y_suelo + 2, 9, 4, (220, 50, 50), lazo_blanco)   # Rojo centro
        dibujar_regalo(lienzo, centro + 7, y_suelo + 1, 11, 4, (40, 100, 220), lazo_dorado) # Azul
        dibujar_regalo(lienzo, centro + 20, y_suelo, 9, 4, (210, 45, 45), lazo_dorado)      # Rojo der 
        
     # Une todas las filas en un único texto listo para imprimir en terminal
    return "\n".join("".join(fila) for fila in lienzo) 
    
    
    # ======================================
    # Ejecución Principal y Audio
    #=======================================

  # Lanza mpg123 en segundo plano y en bucle infinito (--loop -1) si existe el MP3

proceso_audio = None
if os.path.exists(ARCHIVO_AUDIO):
    proceso_audio = subprocess.Popen(
        ["mpg123", "-q", "-o", "pulse", "-b", "1024", "--loop", "-1", ARCHIVO_AUDIO],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
# Oculta el cursor parpadeante (\033[?25l) y limpia la pantalla (\033[2J)
subprocess.run("clear")
sys.stdout.write("\033[?25l\033[2J")

try:
    paso = 1
    while True:
        filas_ventana = os.get_terminal_size().lines
        lienzo = renderizar_fotograma(paso).splitlines()
        lienzo_ajustado= "\n".join(lienzo[:filas_ventana - 2])
        sys.stdout.write("\033[H" + lienzo_ajustado)
        print("\n\033[1;33m          🎄 ¡FELIZ NAVIDAD Y PRÓSPERO AÑO NUEVO! 🎄\033[0m", end="")
        sys.stdout.flush()          
        paso += 1
        time.sleep(0.35) # Pausa entre fotogramas (4 FPS)
except KeyboardInterrupt: 
    pass # cierra la terminal y la ejecución del Árbol de navidad y la música con ctrl + c
finally:
    sys.stdout.write("\033[?25h\033[0m\n") # Restaura el cursor
    if proceso_audio:
        proceso_audio.terminate()