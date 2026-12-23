# 🎄 Árbol de Navidad 3D en la Terminal

Un script interactivo en Python para renderizar un **árbol de Navidad animado con esferas en 3D, regalos detallados y reproducción de audio de fondo**, todo directamente en la consola utilizando códigos de escape ANSI (*TrueColor*).

## 🚀 Características

* **Renderizado de Esferas 3D:** Simulación de sombreado y volumen sobre caracteres geométricos (`●`, `•`) calculando la distancia al centro y un vector de luz artificial.
* **Cajas de Regalo Detalladas:** Dibujo de regalos con lazos gruesos volumétricos y texturas realistas mediante bloques ANSI (`█`, `▓`, `▒`).
* **Soporte TrueColor (RGB):** Uso completo de la paleta RGB de 24 bits para transiciones de color y luces suaves en terminales compatibles.
* **Compatibilidad Multiplataforma:** Configuración automática para activar el soporte de colores ANSI en consolas Windows (`cmd` / `PowerShell`).
* **Ambiente Navideño:** Diseñado para sincronizarse con música de fondo (`navidad.mp3`).

## 📋 Requisitos Previos

1. **Python 3.7+** instalado en tu sistema.

2. Una terminal moderna con soporte para **TrueColor (24-bit color)** (ej. VS Code Terminal, Windows Terminal, iTerm2, Alacritty). Yo mismo use la terminal de Ubuntu WSL integrada en VS Code tanto dentro cómo fuera del IDE funciona, ya que  cree el Path en mi terminal de distro de Ubuntu.

3. El archivo de audio navideño:
   * Coloca un archivo de sonido llamado `navidad.mp3` en la **misma carpeta** que el script.

## 🛠️ Instalación y Uso

1. Clona este repositorio o descarga el script principal:
   ```bash
   git clone 
   cd TU_REPOSITORIO
   ```

2. Asegúrate de tener el archivo de audio listo:
   ```text
   📁 TU_REPOSITORIO
   ├── 📄 navidad.mp3
   └── 📄 main.py  <- (O el nombre de tu script)
   ```

3. Ejecuta el script:
   Si has construido el Path ejecuta el script  con una palabra por ejemplo navidad.

## ⚙️ Configuración Personalizada

Puedes abrir el script y modificar las variables globales en la sección superior para adaptar el lienzo a tu pantalla:

* `ALTO`: Modifica el número de filas del árbol (por defecto: `30`).
* `ANCHO`: Modifica el ancho total de la simulación en columnas (por defecto: `90`).

## 🧠 ¿Cómo funciona el renderizado 3D?

El script calcula de forma dinámica la intensidad de la luz para cada carácter de las esferas utilizando la siguiente fórmula matemática de atenuación:

$$\text{luz} = 1.0 - (\text{distancia} \times 0.45) - \frac{dx}{\text{radio}_x \times 3.5}$$

Esto genera un punto de brillo desplazado que imita una **fuente de luz externa**, dando volumen tridimensional a un entorno de texto plano.

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si deseas añadir animaciones de luces parpadeantes, copos de nieve cayendo o soporte para más formatos de audio, no dudes en enviar un *Pull Request*.

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. ¡Siéntete libre de usarlo para desear felices fiestas a tus amigos desarrolladores!
