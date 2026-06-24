

# Criterio para crear la variable respuesta swing en base a la variable description


Se definen las categorías de la variable description y al final de cada una se escribe (0), (1) o (Indefinido) indicando "No hubo swing", "Sí hubo swing", "Puede haber hecho o no swing" respectivamente.

**ball**: Una bola es un lanzamiento que no entra en la zona de strike en el aire y no es golpeado por el bateador. Si el lanzamiento toca el suelo y rebota a través de la zona de strike, es una "bola". (0)

**foul**: Las líneas y los postes de foul se utilizan para delimitar el territorio válido y, por lo tanto, determinar qué constituye una bola de foul.
Cualquier pelota bateada que contacte por primera vez a un jugador de campo mientras se encuentra en territorio de foul se considera foul. Si no es tocada por un jugador de campo en territorio válido, cualquier pelota bateada que contacte por primera vez el campo en territorio de foul más allá de la primera o tercera base (considerando las líneas de foul y los postes de foul como territorio válido) se considera foul. Las pelotas bateadas que contactan por primera vez el campo entre el plato de home y la primera o tercera base se consideran foul si posteriormente no rebotan o contactan directamente con ninguna de las bases, si no pasan ninguna de las bases mientras se encuentran en territorio válido, o si finalmente se detienen en algún punto del territorio válido entre el plato de home y cualquiera de las bases.
Las pelotas bateadas que salen del parque con un elevado a la izquierda del poste de foul del jardín izquierdo o a la derecha del poste de foul del jardín derecho, sin golpear el poste en ninguno de los casos, se consideran foul. (1)

**hit_into_play**: Un hit se produce cuando un bateador conecta la pelota dentro del territorio válido y llega a base sin que sea por un error o una jugada de selección del fildeador. En el béisbol existen cuatro tipos de hits: sencillos, dobles, triples y jonrones. Los cuatro cuentan por igual para calcular el promedio de bateo. Si un jugador es eliminado al intentar avanzar una base extra (por ejemplo, al convertir un sencillo en un doble), aun así se considera un hit. (1)

**called_strike**: Para que se cante un strike, parte de la bola debe cruzar parte del plato mientras se encuentra en la zona de strike. El bateador no hace swing pero la pelota pasa por la zona strike. (0)

**swinging_strike**: ocurre cuando el bateador realiza un movimiento completo con el bate (swing) intentando golpear la pelota, pero falla por completo y no hace contacto con ella. (1)

**blocked_ball**: Una pelota bateada o lanzada en juego que es tocada, detenida o manipulada por una persona ajena al juego, o que toca cualquier objeto que no forma parte del equipo oficial o del área de juego oficial. Tal suceso provoca que la pelota quede muerta. (Indefinido)

**foul_tip**:  bola bateada que va rápida y directamente del bate al receptor y es atrapada legalmente. No es un foul tip a menos que sea atrapada, y cualquier foul tip que sea atrapada es un strike, y la bola está en juego. (1)

**swinging_strike_blocked**: El bateador sí hizo swing, falló, y además el catcher tuvo que bloquear la pelota. (1)

**hit_by_pitch**: ocurre cuando un bateador es golpeado directamente por un lanzamiento del pitcher. (Indefinido) 


**foul_bunt**: Un toque de bola que cae en territorio de foul. Si un bateador realiza un toque de bola de foul después de dos strikes, se cuenta como un tercer strike. (1)

**missed_bunt**: ocurre cuando el bateador cuadra el cuerpo e intenta realizar un toque de bola (bunt), pero falla por completo y no hace contacto con la pelota. (1)

**bunt_foul_tip**: ocurre cuando el bateador intenta realizar un toque de bola (bunt), el bate apenas roza la pelota de forma leve, y esta viaja directo a gran velocidad hacia las manos del receptor (catcher), quien la atrapa de manera limpia y directa. (1)

**pitchout**: Un movimiento defensivo realizado con un corredor en base en el que el lanzador lanza deliberadamente la pelota alta y alejada de la zona de strike para que el receptor pueda atraparla fácilmente y lanzarla a una base que un corredor podría estar intentando robar. El lanzamiento se realiza desviado para evitar que el bateador haga swing y para darle al receptor la mejor posición. Se utiliza cuando se espera un robo de base, un toque de bola o un hit-and-run, y es una jugada que debe coordinarse cuidadosamente entre el lanzador, el receptor y el jugador de cuadro involucrado. En la mayoría de los casos, el receptor o el mánager ordenan la jugada. A veces se escribe "pitch-out". (Indefinido). 


**foul_pitchout**: Se utiliza para registrar una jugada sumamente inusual: cuando la defensa ejecuta un lanzamiento de desvío (pitchout), pero el bateador, de manera forzada o por instinto, hace un swing desesperado y logra rozar la pelota enviándola a zona de foul. (1)


Luego se investigó un poco más sobre las categorías indefinidas.

**bloqued_ball**: Si el bateador hizo swing a una pelota que fue al suelo y el catcher bloqueó, se anotará como un Strike. Si no hizo swing, simplemente se anotará como un Ball. El bateador no hizo swing, fue bola y el catcher la bloqueó. Entonces se la determina como (0)

**hit_by_pitch**: Si intenta batear y la pelota lo golpea durante el swing, normalmente no se anota como *hit by pitch*. Es *hit by pitch* cuando la pelota toca al bateador pero éste no intenta batear. Entonces se lo considera (0)

**pitchout**: El bateador casi nunca intenta batear un lanzamiento diseñado para quedar fuera de su alcance. Entonces se lo clasifica como (0)






# Referencias

- https://www.mlb.com/glossary
- https://www.mlb.com/glossary/rules, https://mktg.mlbstatic.com/mlb/
- official-information/2025-official-baseball-rules.pdf
- https://www.baseball-almanac.com

