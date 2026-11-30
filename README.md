# Batalla Naval

Juego de Batalla Naval en Python que se juega en la terminal. Esta primera entrega (Fase 3) incluye el **modo local** (jugador contra la CPU). El modo en red (servidor y cliente por sockets TCP) y la interfaz gráfica están previstos para la siguiente etapa (1 de diciembre).

**Equipo:** César Alcocer, Víctor Páez y José Cañizares.

## Estado del proyecto

| Parte | Estado |
|---|---|
| Lógica del juego (`game_logic.py`) | Lista |
| Modo local contra la CPU (`juego.py`) | Lista |
| Modo en red (`server.py`, `client.py`) | Lista |
| Interfaz gráfica | Pendiente (1 de diciembre) |
| Emoji de fuego al dañar un barco | Pendiente (pedido de un profesor) |
| Sonidos: agua al fallar, explosión o golpe metálico al acertar | Pendiente (pedido de un profesor) |

## Cómo ejecutarlo

Requiere Python 3.6 o superior. No hay que instalar nada extra.

```
python Archivos/juego.py
```

## Cómo se juega

- Cada jugador tiene una flota de 5 barcos colocada al azar: Portaaviones (5 casillas), Acorazado (4), Crucero (3), Submarino (3) y Destructor (2).
- En tu turno escribes una coordenada: **letra de la fila (A a J) y número de la columna (1 a 10)**, por ejemplo `B5`.
- El tablero de la izquierda es tu flota y el de la derecha son tus disparos.
- Símbolos: `~` agua, `B` barco, `X` tocado, `O` disparo al agua.
- Gana quien hunda primero toda la flota del rival.

## Estructura del repositorio

```
ProyectoJuego/
| Archivos/
  | game_logic.py     Reglas del juego (tableros, disparos, CPU, conexión)
  | juego.py          Juego en la terminal (modo local)
  | server.py         Servidor del modo en red (pendiente)
  | client.py         Cliente del modo en red (pendiente)
| pruebas/          Pruebas de cada parte de game_logic.py
  | game_logic.py
  | pruebas_batalla_naval.zip (Contiene 13 pruebas del código)
| BITACORA_CONFLICTOS.md       Bitácora de gestión de conflictos
| LICENSE
| README.md
```

## Declaración de autoría

| Archivo | Autor(es) |
|---|---|
| `game_logic.py` | José Cañizares, con la ayuda de Claude |
| `juego.py` | José Cañizares, con la ayuda de Claude |
| `server.py` y `client.py` | César Alcocer, con la ayuda de Claude |
| Diagrama arquitectónico | César Alcocer |
| `interfaz.py` | Víctor Paez, con la ayuda de Claude |
| Diagramas funcionales | Víctor Paez, con la ayuda de Claude |
| README, LICENSE, bitácora | Todos |

## Licencia

Este proyecto se distribuye bajo la licencia **MIT** (ver el archivo `LICENSE`).

## Librerías utilizadas y sus licencias

Por ahora solo se usa la biblioteca estándar de Python, distribuida bajo la licencia de la Python Software Foundation (PSF License).

| Librería | Para qué se usa |
|---|---|
| `random` | Colocar la flota al azar y barajar los disparos de la CPU |
| `json` | Convertir los mensajes de red a texto y de vuelta |
| `socket` | Conexión TCP del modo en red |

Si en la siguiente etapa se agrega alguna librería externa (por ejemplo, para los sonidos o la interfaz), se anotará aquí con su licencia.

## Créditos

**Código de terceros:** la versión de referencia de `game_logic.py` fue generada por partes con ayuda de Claude. El equipo decidió generarla con IA porque aún no se habían enseñado en clase las herramientas necesarias para hacerlo.

**Uso de inteligencia artificial:** se usó Claude (Anthropic) en este proyecto para:

- Explicar su funcionamiento y guiar su reescritura en lecciones paso a paso, en las que Claude propuso los fragmentos de código y José Cañizares los escribió, probó y ajustó.
- Uso de `sockets` para la creación de `server.py` y `client.py`

**Decisiones del equipo:** el equipo decidió usar IA para la creación del juego, y decidió incorporar los cambios pedidos por un profesor (emoji de fuego al dañar un barco y sonidos al disparar).
**Recursos visuales y de audio:** ninguno por ahora (el juego es de texto).

## Bitácora de gestión de conflictos

Ver `BITACORA_CONFLICTOS.md`.
Batalla Naval (Python)

Juego de Batalla Naval en tablero de 10x10. El menú y la conexión de red (IP y puerto) se manejan por terminal, y la partida se juega en una ventana gráfica (tkinter) donde cada jugador coloca sus barcos con el mouse y dispara haciendo clic. La ventana tiene logo animado, efectos de sonido, animaciones de disparo, explosión y salpicadura, paneles con el estado de cada flota y estadísticas de puntería.

Modos de juego: local (contra la CPU) y en red (Jugador 1 vs Jugador 2 por TCP).

Aviso: proyecto generado con inteligencia artificial. El código de este juego (la lógica, la red, la interfaz gráfica, los efectos de sonido y el reproductor de música), así como este README, fue generado con Claude (Anthropic), una herramienta de IA. El equipo definió qué quería, probó el juego, pidió las correcciones y decidió los cambios. Ver el detalle en Créditos.

Equipo
Integrante	Rol
[César Alcocer]	[Cliente servidor,Diagrama arquitectonico]
[Víctor Páez]	[Interfaz, diagrama de flujo]
[José Cañizares]	[Juego.py,Game logic]
Estructura del proyecto
ProyectoJuego/
├── juego.py        # Punto de entrada: menú por terminal (modo local o en red)
├── server.py       # Socket servidor TCP del Jugador 1
├── client.py       # Conexión del Jugador 2 mediante IP y puerto
├── game_logic.py   # Tableros 10x10, validación de barcos/disparos, CPU y protocolo de red
├── interfaz.py     # Ventana gráfica (tkinter): logo, animaciones, colocación y batalla
├── sonidos.py      # Efectos de sonido sintetizados y reproductor de música
├── musica_menu.mp3    # Música al colocar barcos (Drunken Sailor)
├── musica_batalla.mp3 # Música de la batalla
├── docs/           # Diagramas actualizados (UML, flujo, etc.)
├── BITACORA_CONFLICTOS.md
├── LICENSE
└── README.md
Requisitos y ejecución
Python 3.8 o superior con tkinter (viene incluido en Python para Windows y Mac).
En Linux (Debian/Ubuntu) puede faltar: sudo apt install python3-tk.
No hay que instalar librerías externas.
bash
python juego.py

Modo en red (dos computadoras en la misma red):

El Jugador 1 elige la opción 2 en la terminal. El programa muestra su IP y el puerto (por defecto 5000).
El Jugador 2 elige la opción 3 e ingresa esa IP y el puerto.
Al conectarse, se abre la ventana del juego en ambas computadoras.

Para probar en una sola computadora, usa dos terminales y la IP 127.0.0.1. Si el firewall bloquea la conexión, hay que permitir Python en el puerto elegido.

Cómo se juega
Colocar barcos: haz clic en tu tablero para colocar cada barco (Porta aviones 5, Acorazado 4, Crucero 3, Submarino 3, Destructor 2). Con R o clic derecho lo rotas; "Deshacer" quita el último y "Al azar" coloca toda la flota. Al terminar, pulsa "¡Listo!".
Batalla: cuando ambos jugadores están listos, se dispara haciendo clic en el tablero de la derecha. El Jugador 1 empieza y los turnos se alternan.
Símbolos: casilla roja con fuego = tocado, punto blanco con onda = agua, barco rojo oscuro con X = hundido.
Paneles de flota: debajo de cada tablero se ve qué barcos siguen a flote y cuáles fueron hundidos.
Sonido: la tecla M o el botón "Sonido" lo activan o silencian. En modo local, "Nueva partida" reinicia con barcos nuevos.
Gana quien hunda primero toda la flota rival. Al final, en modo local, se revela la flota de la CPU.
Efectos de sonido

Los sonidos (sonar de inicio, cañonazo, agua, explosión, hundimiento, colocar, error, victoria y derrota) se generan por código en sonidos.py: la primera vez se crean como .wav en la carpeta temporal del sistema. Se reproducen con winsound en Windows, afplay en Mac y paplay/aplay en Linux. Si el equipo no tiene cómo reproducir audio, el juego funciona igual en silencio. Para escucharlos todos: python sonidos.py.

Música (opcional)

Coloca estos archivos en la carpeta del proyecto (o en una subcarpeta musica/), en formato .mp3, .wav o .m4a:

Archivo	Cuándo suena
musica_menu	En bucle mientras colocas tus barcos (y mientras esperas al rival en red)
musica_batalla	En bucle durante toda la batalla (se apaga al terminar la partida)

La música suena al 30 % de volumen para no tapar los efectos; se cambia con VOLUMEN_MUSICA en sonidos.py. Si no están, el juego funciona igual. La tecla M también silencia la música de la batalla.

La música se apaga siempre al cerrar el juego, aunque se cierre de golpe (Cmd+Q / "Salir de Python", cerrar la terminal o el botón de detener del editor). Para eso, cada canción se reproduce junto a un pequeño guardián (un comando de sh) que revisa cada 0,2 segundos si Python sigue abierto y, si no, apaga la canción.

Compatibilidad (macOS y pantallas pequeñas)
Tamaño de la ventana: el juego mide la altura de la pantalla y achica los tableros y el logo si hace falta (por ejemplo en laptops de 1366×768). Luego fija el tamaño exacto de la ventana y la centra, porque en macOS podía abrirse encogida.
Botones: en macOS los botones normales de tkinter ignoran el color de fondo y el texto blanco quedaba invisible. Por eso los botones están hechos con etiquetas (BotonPlano), que sí muestran el azul y se iluminan al pasar el mouse.
Nombres en el panel: el ancho de cada nombre se mide con la fuente real del sistema para que no se pegue a sus cuadritos, y el portaaviones se muestra como "Porta aviones". Por dentro conserva su nombre original para que el modo en red siga funcionando.
Cierre: Cmd+Q y el menú "Salir de Python" cierran el juego igual que el botón X, apagando la música y las animaciones.
Declaración de Autoría

Este proyecto fue diseñado y desarrollado por los integrantes del equipo listados arriba como parte de la asignatura [NOMBRE DE LA ASIGNATURA], en [INSTITUCIÓN]. El código fuente fue generado con inteligencia artificial (Claude, de Anthropic) a partir de las indicaciones del equipo, que lo probó y decidió cada cambio. El material de terceros (herramientas de IA, música) se indica con su fuente y alcance:

Consulta la sección Créditos al final de este archivo.
Licenciamiento Open Source

El código de este repositorio se distribuye bajo la licencia MIT (ver archivo LICENSE). Esto permite usar, copiar, modificar y distribuir el software, siempre que se conserve el aviso de copyright y la licencia.

Librerías utilizadas y sus licencias

Todas son parte de la biblioteca estándar de Python.

Librería	Uso en el proyecto	Licencia
tkinter	Ventana gráfica, animaciones y clics del mouse (interfaz.py)	PSF License
socket	Comunicación TCP entre jugadores (server.py, client.py)	PSF License
threading, queue	Escuchar la red sin congelar la ventana (interfaz.py)	PSF License
json	Formato de los mensajes de red	PSF License
random	Colocación aleatoria de barcos e IA de la CPU	PSF License
string	Letras de las filas del tablero	PSF License
wave, array, math	Síntesis y escritura de los efectos de sonido (sonidos.py); math también para las olas y animaciones	PSF License
subprocess, shutil, tempfile, os, sys	Guardar y reproducir los sonidos según el sistema operativo	PSF License
winsound, ctypes	Reproducir sonidos y música en Windows	PSF License
atexit	Apagar la música al cerrar el programa	PSF License
time	Sincronizar animaciones con los mensajes de red	PSF License

Python se distribuye bajo la PSF License, una licencia permisiva compatible con la licencia MIT. El proyecto no depende de librerías externas.

Créditos
Código de terceros: no se copiaron fragmentos de código de otros proyectos.
Librerías: solo la biblioteca estándar de Python (ver la tabla de arriba), bajo PSF License.
Uso de IA (generado con IA): el código del proyecto fue generado con Claude (Anthropic), una herramienta de inteligencia artificial:
game_logic.py, server.py, client.py y juego.py: lógica del juego, conexión en red y menú.
interfaz.py: ventana gráfica, logo animado, barcos dibujados, animaciones de disparo, paneles de flota, estadísticas y arreglos para macOS.
sonidos.py: los 11 efectos de sonido sintetizados, el reproductor de música, el control de volumen y el guardián que apaga la música al cerrar.
La simplificación posterior del código (sintaxis más sencilla, comentarios en español y menos líneas), este README.md, el LICENSE y los ejemplos de la bitácora.
El equipo definió los requisitos, probó el juego en sus computadoras, reportó los problemas, eligió la música y decidió cada cambio.
Recursos visuales: el logo, los barcos, el ícono de la ventana y las animaciones se dibujan con tkinter (formas y colores definidos en el propio código). No se usan imágenes, íconos ni fuentes de terceros.
Sonidos: sintetizados por el propio código (sonidos.py). No se usan archivos de audio de terceros.
Música: musica_menu.mp3 = "Drunken Sailor" (versión de The Irish Rovers); musica_batalla.mp3 = [nombre y autor de la canción épica]. Son grabaciones con derechos de autor de sus dueños, usadas solo con fines educativos; no forman parte de la licencia MIT del código. [Completar la fuente de cada archivo.]
Diagramas: [indicar con qué herramienta se hicieron, por ejemplo draw.io, y quién los elaboró].
