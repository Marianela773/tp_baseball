import polars as pl

###################################################################
# CREAR Y = swing
###################################################################


def crear_swing(df: pl.DataFrame) -> pl.DataFrame:

    # ------------------------------------------------------------------- #
    # Creación de la variable respuesta *swing*
    #-------------------------------------------------------------------- #

    # Para determinar el comportamiento de los bateadores, se utiliza la variable `description` para crear una nueva variable binaria denominada `swing`.
    # El objetivo de esta variable es indicar la acción del jugador en una respuesta dicotómica:
    # - 1: indica que el bateador realizó un intento de golpe (hizo *swing*)
    # - 0: indica que el bateador decidió no intentar golpear la pelota (no hizo *swing*).

    # La justificacion detallada del criterio utilizado en el mapeo de cada una de las categorías originales para construir la variable `swing` se encuentra documentada en el archivo `NOTAS.md`.


    # 1. Definimos la lista de categorías que SI consideramos un swing

    swings_categorias = [
        'foul', 'hit_into_play', 'swinging_strike', 'foul_tip', 
        'swinging_strike_blocked', 'foul_bunt', 'missed_bunt', 
        'bunt_foul_tip', 'foul_pitchout'
    ]

    # 2. Creamos la nueva columna y=swing y eliminamos description
    return (
        df.with_columns(
            pl.when(pl.col("description").is_in(swings_categorias))
            .then(1)
            .otherwise(0)
            .alias("swing")
        )
        .drop("description")
    )



###################################################################
# TRANSFORMACIONES 
###################################################################



# Fc para hacer que plate_z sea 0 cuando tiene valores negativos

def corregir_plate_z(df: pl.DataFrame) -> pl.DataFrame:

    # ------------------------------------------------------------------- #
    # plate_z
    #-------------------------------------------------------------------- #

    # Como la variables plate_z es posiscion vertical de la pelota cuando pasa el homeplate
    # la consideramos como una distancia, y esta toma valores negativos, esto no tiene sentido matematicamente
    # por lo tanto se convierten estos valores a 0

    # Convertimos los plate_z negativos a cero.
    return df.with_columns(
        pl.when(pl.col("plate_z") < 0)
          .then(0)
          .otherwise(pl.col("plate_z"))
          .alias("plate_z")
    )



# Fc para crear una variable que dice si la pelota cayo dentro de la zona de 
# strike (a partir de las 4 vars que indican donde cayo la pelota y luego se 
# eliminan esas variables)

def crear_is_strike_zone(df: pl.DataFrame) -> pl.DataFrame:

    # ------------------------------------------------------------------- #
    # Creamos la variable is_strike_zone
    #-------------------------------------------------------------------- #
    df = df.with_columns(
        pl.when(
            (pl.col("plate_x") >= -0.71) & (pl.col("plate_x") <= 0.71) &
            (pl.col("plate_z") >= pl.col("sz_bot")) & (pl.col("plate_z") <= pl.col("sz_top"))
        )
        .then(pl.lit("Yes"))
        .otherwise(pl.lit("No"))
        .alias("is_strike_zone")
    )

    # ------------------------------------------------------------------- #
    # Eliminamos plate_x, plate_z, sz_bot y sz_top
    #-------------------------------------------------------------------- #
    return df.drop(["plate_x", "plate_z", "sz_bot", "sz_top"])
