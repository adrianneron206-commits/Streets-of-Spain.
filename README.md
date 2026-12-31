# Streets of Spain

## Concepto general

**Streets of Spain** es un videojuego de acción y lucha callejera (Beat 'em Up) en 2D, inspirado en los clásicos arcade como *Streets of Rage*. Está ambientado en distintos escenarios de España y combina combates directos con humor, situaciones absurdas y personajes extravagantes.

El jugador recorrerá calles, pueblos, bares, plazas y otros lugares reconocibles, enfrentándose a grupos de enemigos con vestimentas, personalidades y estilos de lucha diferentes. La aventura incluirá enemigos especiales —entre ellos, gemelos que combaten en equipo— y jefes finales con ataques propios. El objetivo será superar las distintas zonas y oleadas hasta llegar al final del recorrido.

## Características principales

- **Combate:** golpes rápidos, ataques fuertes y combos.
- **Movimiento:** desplazamiento en cuatro direcciones, incluido el movimiento en profundidad típico del género.
- **Personajes:** un protagonista jugable, enemigos variados, gemelos y jefes finales.
- **Escenarios:** calles, pueblos, bares, plazas e interiores inspirados en España.
- **Objetos:** armas, comida y otros objetos que se pueden recoger.
- **Progresión:** distintas zonas y oleadas de enemigos.
- **Tono:** humorístico y exagerado, con referencias culturales y situaciones absurdas.

Los personajes y enemigos se plantean como figuras de ficción cómicas y peculiares, no como representaciones literales de personas o comunidades.

## Estilo visual

El juego tendrá gráficos 2D, personajes animados y escenarios laterales con movimiento en profundidad. Busca transmitir la sensación de un arcade clásico con una identidad española propia.

## Plataforma y tecnología

- **Plataforma objetivo:** PC con Windows.
- **Tecnología prevista:** Python y Pygame.
- **Género:** Beat 'em Up 2D.

## Objetivo del proyecto

Desarrollar un videojuego completo y divertido que combine la jugabilidad clásica de los Beat 'em Up con una ambientación humorística inspirada en lugares, personajes y situaciones de España: una aventura callejera con personalidad propia.

## Guía del repositorio

El proyecto está dividido en carpetas para mantener separados los recursos, el código, los niveles, la documentación y las pruebas.

### Archivos principales

| Archivo | Función |
| --- | --- |
| `main.py` | Punto de entrada que iniciará y ejecutará el videojuego. |
| `config.py` | Configuración general, como resolución, FPS y título. |
| `requirements.txt` | Dependencias necesarias para ejecutar el proyecto. |
| `README.md` | Descripción del juego y guía del repositorio. |
| `.gitignore` | Archivos y carpetas que Git debe ignorar. |

### Recursos: `assets/`

Contiene los recursos visuales y sonoros del videojuego:

- `images/player/`: sprites del protagonista, organizados por animación: `idle/`, `walk/`, `run/`, `attack/`, `damage/` y `death/`.
- `images/player/walk/el_xokas_walk.png` y `el_xokas_walk_left.png`: animaciones de cinco fotogramas para caminar a derecha/izquierda con D/A.
- `images/player/damage/el_xokas_damage.png`: animación de ocho fotogramas que se reproduce cuando un enemigo daña a El Xokas.
- `images/player/death/el_xokas_death.png`: animación de ocho fotogramas que se reproduce cuando la vida de El Xokas llega a cero.
- `images/player/attack/el_xokas_punch.png`: animación de cinco fotogramas del puñetazo de El Xokas.
- `images/player/attack/el_xokas_punch_2.png`: animación del segundo puñetazo, que se encadena al pulsar Ñ de nuevo durante el primero.
- `images/player/attack/el_xokas_punch_3.png`: animación del tercer puñetazo, que se encadena con una tercera pulsación de Ñ durante el combo.
- `images/player/attack/el_xokas_punch_4.png`: animación del cuarto y último puñetazo, que se encadena con una cuarta pulsación de Ñ durante el combo.
- `images/enemies/enemy_01/enemy_01_basic.png`: imagen base del enemigo básico 1.
- `images/enemies/enemy_01/enemy_01_idle_left.png` y `enemy_01_idle_right.png`: posturas de reposo del enemigo básico 1 mirando a izquierda/derecha.
- `images/enemies/enemy_01/enemy_01_walk.png` y `enemy_01_walk_right.png`: animaciones de ocho fotogramas del enemigo básico 1 para caminar a izquierda y derecha.
- `images/enemies/enemy_01/enemy_01_attacks.png`: dos animaciones de cinco fotogramas para los ataques del enemigo básico 1.
- `images/enemies/enemy_01/enemy_01_death.png`: animación de muerte de ocho fotogramas; el enemigo cae tras cuatro puñetazos y desaparece a los dos segundos.
- `images/player/portraits/`: retratos de los personajes en el menú de selección.
- `images/enemies/`: enemigos normales, separados en `enemy_01/`, `enemy_02/`, `enemy_03/` y recursos compartidos en `common/`.
- `images/twins/`: recursos de los dos gemelos.
- `images/bosses/`: recursos de los jefes finales.
- `images/backgrounds/`: fondos para calles, pueblos, bares e interiores.
- `images/backgrounds/streets/level_01_stage_01.png`: escenario de la primera etapa del nivel 1.
- `images/backgrounds/streets/level_01_stage_02.png`: escenario de la segunda etapa del nivel 1, conectado a continuación de la primera.
- `images/objects/`: armas, comida y decoración.
- `images/effects/`: efectos visuales de golpes y habilidades.
- `images/ui/`: elementos de la interfaz.
- `images/menus/`: recursos visuales de los menús.
- `images/menus/game_over.png`: pantalla de Game Over; cuenta de 9 a 0 y reinicia el nivel automáticamente, o antes con Espacio/Enter.
- `sounds/`: música y efectos, organizados en `music/`, `player/`, `enemies/`, `combat/` y `environment/`.
- `sounds/music/menu_music.mp3`: música en bucle del menú principal; se detiene al iniciar partida.
- `fonts/`: tipografías utilizadas en el juego.

### Código: `src/`

Contiene los módulos principales del videojuego:

| Carpeta | Función |
| --- | --- |
| `player/` | Movimiento, animaciones y estadísticas del jugador. |
| `enemies/` | Modelo y ciclo de vida (`enemy.py`, `enemy_manager.py`) y encuentros temporizados (`spawn_manager.py`). |
| `twins/` | Comportamiento y ataques de los gemelos. |
| `bosses/` | Jefes finales y sus comportamientos. |
| `combat/` | Ataques, zonas de impacto y gestión del daño. |
| `world/` | Secuencia de etapas, coordenadas del mundo, cámara visual y condiciones de salida (`level_manager.py`). |
| `camera/` | Movimiento de la cámara durante la partida. |
| `objects/` | Objetos que aparecen en los escenarios y se pueden recoger. |
| `systems/` | Sistemas generales de vida, puntuación, animación y guardado. |
| `ui/` | Interfaz, barras de vida y botones. |
| `scenes/` | Menú, partida, pausa, victoria y derrota. |

### Niveles: `levels/`

Organiza los niveles del videojuego. Cada carpeta (`level_01/`, `level_02/` y `level_03/`) contiene archivos para definir el escenario y los enemigos que aparecen.

### Documentación: `docs/`

| Archivo | Función |
| --- | --- |
| `GDD.md` | Documento de diseño general del videojuego. |
| `development.md` | Notas y seguimiento del desarrollo. |
| `characters.md` | Información de los personajes. |
| `enemies.md` | Información de los enemigos. |
| `levels.md` | Diseño de los niveles. |
| `controls.md` | Controles del videojuego. |
| `assets_list.md` | Lista de recursos gráficos y sonoros necesarios. |

### Pruebas: `tests/`

Contiene pruebas para comprobar las distintas partes del juego: `test_player.py`, `test_combat.py` y `test_enemies.py`.

## Funcionamiento previsto

1. `main.py` inicializa Pygame y carga la configuración de `config.py`.
2. Se muestra el menú principal; al iniciar partida, se abre la selección de personajes con tres espacios reservados para sus imágenes.
3. El jugador elige un personaje con las flechas y Enter/Espacio, o haciendo clic en su tarjeta.
4. Al confirmar a El Xokas, se muestra el mapa de la etapa 1; A/D mueve al personaje, W/S cambia entre los carriles inferior y superior y Ñ ejecuta un puñetazo.
5. Durante la partida se gestionan el movimiento, el combate, la vida, el daño y la puntuación.
6. Al terminar el nivel, se muestra la pantalla de victoria o derrota.

## Orden recomendado de desarrollo

1. Preparar la estructura del proyecto.
2. Crear la ventana y el menú principal.
3. Programar el movimiento y las animaciones del jugador.
4. Crear el sistema de combate.
5. Programar los enemigos.
6. Añadir los gemelos y los jefes finales.
7. Crear los escenarios y niveles.
8. Añadir objetos y elementos interactivos.
9. Crear la interfaz y añadir sonidos.
10. Realizar pruebas y corregir errores.

## Instalación y ejecución

Instala las dependencias desde la carpeta raíz del proyecto:

```bash
pip install -r requirements.txt
```

Inicia el juego con:

```bash
python main.py
```

## Estado del proyecto

El proyecto se encuentra en una fase inicial. La estructura de carpetas y archivos sirve como base de organización; las dependencias y funcionalidades del videojuego se irán implementando progresivamente.