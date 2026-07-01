

# Criterio para crear la variable respuesta swing en base a la variable description

Se investiga el significado de cada categoría de la variable `description` utilizando las definiciones oficiales de *baseball* y se las clasifica según indican si el bateador había intentado batear.

Se escribe (0), (1) o (Indefinido) indicando "No hubo *swing*", "Sí hubo *swing*", "Puede haber hecho o no *swing*" respectivamente.

Las categorías **swinging_strike**, **swinging_strike_blocked** y **missed_bunt** se clasifican como *swing* (1) porque el bateador realiza un intento de bateo, aunque no logre contactar la pelota. Además **foul**, **foul_tip**, **foul_bunt**, **bunt_foul_tip**, **foul_pitchout** y **hit_into_play** también se consideran *swing* (1), ya que en todos los casos existe contacto entre el bate y la pelota, independientemente del resultado de la jugada.

Por otro lado, **ball** y **called_strike** se clasifican como no *swing* (0), ya que el bateador no intenta batear. En el primer caso deja pasar un lanzamiento fuera de la zona de *strike* y, en el segundo, deja pasar un lanzamiento que atraviesa la zona de *strike*.

Las categorías **blocked_ball**, **hit_by_pitch** y **pitchout** se consideran (Indefinido), por lo que se revisó con mayor detalle su significado. Se determina que **blocked_ball** corresponde a un lanzamiento fuera de la zona de *strike* que el *catcher* bloquea sin que exista un intento de bateo; **hit_by_pitch** ocurre cuando el bateador recibe un pelotazo sin intentar golpear la pelota; y **pitchout** es un lanzamiento intencionalmente alejado de la zona de *strike* para evitar que el bateador haga *swing*, además, cuando el bateador sí realiza un *swing* sobre este tipo de lanzamiento, el evento se registra como **foul_pitchout**, categoría que ya fue clasificada como *swing*. En consecuencia, las categorías **blocked_ball**, **hit_by_pitch** y **pitchout** se clasifican como no *swing* (0).




# Referencias

- https://www.mlb.com/glossary
- https://mktg.mlbstatic.com/mlb/official-information/2025-official-baseball-rules.pdf
- https://www.baseball-almanac.com

