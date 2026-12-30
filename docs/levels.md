# Niveles

## Nivel 1

El nivel 1 tendrá cuatro etapas:

1. **Etapa 1:** escenario de calle nocturna guardado en `assets/images/backgrounds/streets/level_01_stage_01.png`.
2. **Etapa 2:** pendiente.
3. **Etapa 3:** pendiente.
4. **Etapa 4:** pendiente.

Las cuatro posiciones están declaradas en `levels/level_01/level.py`; por ahora solo la primera tiene un fondo asignado. Al confirmar a El Xokas se muestra el borde izquierdo de este mapa y el personaje aparece al inicio, en el carril 1 (inferior). W cambia suavemente al carril 2 (superior) y S vuelve al 1; A/D permiten caminar horizontalmente con las animaciones correspondientes y la cámara sigue el avance. El enemigo básico 1 aparece dentro de la vista de la cámara, al lado del jugador, y camina hacia él con una dirección y un carril aleatorios. Puede haber hasta tres enemigos activos.