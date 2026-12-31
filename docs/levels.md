# Niveles

## Nivel 1

El nivel 1 tendrá cuatro etapas:

1. **Etapa 1:** escenario de calle nocturna guardado en `assets/images/backgrounds/streets/level_01_stage_01.png`.
2. **Etapa 2:** pendiente.
3. **Etapa 3:** pendiente.
4. **Etapa 4:** pendiente.

Las cuatro posiciones están declaradas en `levels/level_01/level.py`; por ahora solo la primera tiene un fondo asignado. Al confirmar a El Xokas, el jugador aparece en el marcador verde del mapa y juega en el carril 1 (inferior); W cambia suavemente al carril 2 (superior) y S vuelve al 1. A/D permiten caminar horizontalmente y la cámara sigue el avance.

Los 13 puntos rojos y sus carriles están definidos en `levels/level_01/enemies.py`. El nivel utiliza cuatro encuentros finitos de 2, 3, 4 y 4 enemigos, con 0,8 segundos entre apariciones y una pausa de 2 segundos entre encuentros. El siguiente encuentro no empieza hasta que todos los enemigos del actual han sido derrotados y han terminado su animación de muerte. Cada encuentro elige puntos candidatos explícitos; puede reutilizar coordenadas en encuentros distintos, pero no genera enemigos indefinidamente.

Si un punto queda fuera del escenario o demasiado cerca del jugador, el sistema prueba otro punto asignado al encuentro y aplaza la aparición si no hay uno seguro. Se conserva el carril del marcador. Los enemigos fuera de cámara permanecen activos y no cuentan como derrotados. Por ahora todos los grupos usan Enemy 1, el único tipo con sprites implementados; el sistema queda preparado para añadir tipos cuando existan sus recursos y comportamiento. Enemy 1 conserva sus 4 golpes de vida y su animación de muerte de 2 segundos.