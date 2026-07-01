# Criterio para crear la variable respuesta *swing* en base a la variable *description*

Se investiga el significado de cada categoría de la variable `description` utilizando las definiciones oficiales de *baseball* y se las clasifica según indican si el bateador había intentado batear.

Se escribe (0), (1) o (Indefinido) indicando "No hubo *swing*", "Sí hubo *swing*", "Puede haber hecho o no *swing*" respectivamente.

Las categorías **swinging_strike**, **swinging_strike_blocked** y **missed_bunt** se clasifican como *swing* (1) porque el bateador realiza un intento de bateo, aunque no logre contactar la pelota. Además **foul**, **foul_tip**, **foul_bunt**, **bunt_foul_tip**, **foul_pitchout** y **hit_into_play** también se consideran *swing* (1), ya que en todos los casos existe contacto entre el bate y la pelota, independientemente del resultado de la jugada.

Por otro lado, **ball** y **called_strike** se clasifican como no *swing* (0), ya que el bateador no intenta batear. En el primer caso deja pasar un lanzamiento fuera de la zona de *strike* y, en el segundo, deja pasar un lanzamiento que atraviesa la zona de *strike*.

Las categorías **blocked_ball**, **hit_by_pitch** y **pitchout** se consideran (Indefinido), por lo que se revisó con mayor detalle su significado. Se determina que **blocked_ball** corresponde a un lanzamiento fuera de la zona de *strike* que el *catcher* bloquea sin que exista un intento de bateo; **hit_by_pitch** ocurre cuando el bateador recibe un pelotazo sin intentar golpear la pelota; y **pitchout** es un lanzamiento intencionalmente alejado de la zona de *strike* para evitar que el bateador haga *swing*, además, cuando el bateador sí realiza un *swing* sobre este tipo de lanzamiento, el evento se registra como **foul_pitchout**, categoría que ya fue clasificada como *swing*. En consecuencia, las categorías **blocked_ball**, **hit_by_pitch** y **pitchout** se clasifican como no *swing* (0).

# Creación de la variable is_strike_zone

Las variables `plate_x` y `plate_z` representan las posiciones horizontal y vertical de la pelota cuando cruza el plato, respectivamente. El ancho de la zona de *strike* es determinado por el ancho del plato. Por otro lado `sz_bot` y `sz_top` indican los límites inferior y superior de la zona de *strike*. A partir de esa información se genera la variable binaria `is_strike_zone`, que toma valor 1 cuando el lanzamiento pasa por la zona de *strike* y 0 en caso contrario.

Una vez creada esta variable, se eliminan `plate_x`, `plate_z`, `sz_bot` y `sz_top`del conjunto de datos utilizado en los modelos que incorporan esa transformación, ya que `is_strike_zone` resume la información de interés contenida en dichas variables.

# Exclusión de variables en los modelos

Se decide excluir a las variables `batter` y `pitcher` que identifican al bateador y al lanzador asociados al evento de juego, respectivamente. Presentan una gran cantidad de categorías distintas, lo que incrementaría la complejidad del modelo. Además, al entrenar los modelos con datos de la temporada 1 y utilizarlos para predecir sobre la temporada 2, es esperable que aparezcan bateadores y lanzadores que no estuvieron presentes durante el entrenamiento. Esto daría lugar a categorías no observadas previamentee, dificultando su tratamiento y disminuyendo la calidad de las predicciones.



# Fuentes consultadas para entender *baseball*

- https://www.mlb.com/glossary
- https://mktg.mlbstatic.com/mlb/official-information/2025-official-baseball-rules.pdf
- https://www.baseball-almanac.com

