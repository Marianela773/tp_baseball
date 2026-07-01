# TP *Baseball* - Predicción de *Swing*

## Objetivo

Este proyecto tiene como objetivo construir un modelo que permita estimar la probabilidad de que un bateador haga *swing* ante un determinado *pitcheo*.

Se cuenta con datos de una primera temporada que son utilizados para:

1. Explorar el problema y las variables disponibles.

2. Definir la variable objetivo (`swing`) a partir de la variable `desciption`.

3. Entrenar distintos modelos de clasificación.

4. Evaluar y comparar sus predicciones.

Con el modelo final seleccionado se generan predicciones para los *pitcheos* de una segunda temporada.

## Estructura

```text
.
├── datos/                                     
│   ├── 01_crudos/                             # Datos originales
│   └── 02_resultado/                          # Resultado final
├── notebooks/
│   ├── 01_descriptivo_univariado.ipynb        # Análisis exploratorio univariado
│   ├── 02_descriptivo_bivariado.ipynb         # Análisis exploratorio bivariado
│   └── 03_modelos.ipynb                       # Entrenamiento, evaluación de modelos y generación de resultados
├── scripts/
│   └── funciones.py                           # Funciones auxiliares
├── .gitignore
├── NOTAS.md                                   # Criterios y decisiones del análisis
├── pyproject.toml    
├── README.md                                  # Este archivo
└── uv.lock                                   
```

## Ambiente de trabajo

Este proyecto usa `uv` para administrar Python y las dependencias.

### Instrucciones
1. Instalar `uv` (si no lo tenés)

2. Clonar el repositorio

```bash
git clone https://github.com/Marianela773/tp_baseball.git
cd tp_baseball
```
3. Crear el entorno e instalar dependencias

```bash
uv sync
```
4. Solicitar datos
Los archivos `temporada1.parquet` y `temporada2.parquet` no están incluidos en este repositorio. Es necesario solicitarlos y colocarlos manualmente en la carpeta:

```text
datos/01_crudos/
```
## Análisis
Las *notebooks* que se encuentran en la carpeta `notebooks/` se ejecutan en orden secuencial:

1. `01_descriptivo_univariado.ipynb`: se realiza un análisis exploratorio univariado de `temporada1.parquet`.

2. `02_descriptivo_bivariado.ipynb`: se realiza un análisis exploratorio bivariado de `temporada1.parquet`.

3. `03_modelos.ipynb`: con los datos de `temporada1.parquet`
    - se entrenan y comparan distintos modelos,
    - se selecciona el modelo final según las métricas de evaluación,
    - se aplica el modelo final sobre `temporada2.parquet`,
    - se genera el archivo `validacion.parquet` con el ID de cada *pitcheo* de la temporada 2 y la probabilidad estimada de que el bateador haga *swing*. Se guarda el resultado en:

    ```text
    datos/02_resultado/
    ```




