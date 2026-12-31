# Niveles

## Nivel 1

El nivel 1 admite hasta cuatro etapas:

1. **Etapa 1:** escenario de calle nocturna guardado en `assets/images/backgrounds/streets/level_01_stage_01.png`.
2. **Etapa 2:** escenario conectado a continuación en `assets/images/backgrounds/streets/level_01_stage_02.png`.
3. **Etapa 3:** pendiente.
4. **Etapa 4:** pendiente.

Las etapas con fondo se componen en un único mundo horizontal, sin pantalla de carga ni reinicio del jugador. Al confirmar a El Xokas, aparece en el marcador verde de la primera etapa y juega en el carril 1 (inferior); W cambia suavemente al carril 2 (superior) y S vuelve al 1. A/D permiten caminar horizontalmente y la cámara sigue el avance. Al terminar todos los encuentros y desaparecer los enemigos de una etapa, aparece la indicación GO junto a su salida; caminar a la derecha permite entrar en la siguiente etapa conservando vida, personaje y posición del mundo.

Los 13 puntos rojos de la primera etapa y sus carriles están definidos en `levels/level_01/enemies.py`. La segunda etapa tiene seis puntos definidos en `levels/level_01/stage_02_enemies.py`. Cada etapa utiliza encuentros finitos de 2, 3, 4 y 4 enemigos, con 0,8 segundos entre apariciones y una pausa de 2 segundos entre encuentros. El siguiente encuentro no empieza hasta que todos los enemigos del actual han sido derrotados y han terminado su animación de muerte. Cada encuentro elige puntos candidatos explícitos; puede reutilizar coordenadas en encuentros distintos, pero no genera enemigos indefinidamente.

Si un punto queda fuera del escenario o demasiado cerca del jugador, el sistema prueba otro punto asignado al encuentro y aplaza la aparición si no hay uno seguro. Se conserva el carril del marcador. Los enemigos fuera de cámara permanecen activos y no cuentan como derrotados. Por ahora todos los grupos usan a Amigo Sigarro, el único tipo con sprites implementados; el sistema queda preparado para añadir tipos cuando existan sus recursos y comportamiento. Amigo Sigarro conserva sus 4 golpes de vida y su animación de muerte de 2 segundos.