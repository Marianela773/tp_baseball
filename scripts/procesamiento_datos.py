import polars as pl

# ------------------------------------------------------------------- #
# Lectura de datos
#-------------------------------------------------------------------- #

datos = pl.read_parquet("datos/01_crudos/temporada1.parquet")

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

# 2. Creamos la nueva columna swing
datos = datos.with_columns(
    pl.when(pl.col("description").is_in(swings_categorias))
    .then(1)
    .otherwise(0)
    .alias("swing")
)

# ------------------------------------------------------------------- #
# Eliminamos description
#-------------------------------------------------------------------- #
datos = datos.drop("description")

# ------------------------------------------------------------------- #
# plate_z
#-------------------------------------------------------------------- #

# Como plate_z es una distancia medida desde la altura del suelo, no puede tomar valores negativos.
(
    datos.filter(pl.col("plate_z") < 0)
    .group_by("description")
    .len()
    .sort("len", descending=True)
)

# Estos casos se encontraron principalmente en lanzamientos clasificados como ball,
# blocked_ball y swinging_strike_blocked, lo que sugiere que corresponden a lanzamientos extremadamente bajos.

# Se decide considerar estos casos como posición = 0. 

datos = datos.with_columns(
    pl.when(pl.col("plate_z") < 0)
      .then(0)
      .otherwise(pl.col("plate_z"))
      .alias("plate_z")
)

#datos.select(pl.col("plate_z")).describe()


# ------------------------------------------------------------------- #
# Creamos la variable is_strike_zone
#-------------------------------------------------------------------- #

datos = datos.with_columns(
    pl.when(
        # Condición horizontal: la pelota pasa sobre el home
        (pl.col("plate_x") >= -0.71) & (pl.col("plate_x") <= 0.71) &
        # Condición vertical: está entre el límite inferior y superior de la zona
        (pl.col("plate_z") >= pl.col("sz_bot")) & (pl.col("plate_z") <= pl.col("sz_top"))
    )
    .then(pl.lit("Yes")) # Si cumple ambas, está en zona (Yes)
    .otherwise(pl.lit("No")) # Si no, está fuera (No)
    .alias("is_strike_zone")
)

# ------------------------------------------------------------------- #
# Eliminamos plate_x, plate_z, sz_bot y sz_top
#-------------------------------------------------------------------- #

datos = datos.drop(["plate_x", "plate_z", "sz_bot", "sz_top"])

# ------------------------------------------------------------------- #
# Exportamos el nuevo data
#-------------------------------------------------------------------- #

datos.write_parquet("datos/02_procesados/temporada1_procesado.parquet")
