# Tipología de páginas de este repo

Las tres cosas que se publican y qué lleva cada una. Antes de escribir una
página nueva, identifica en cuál cae.

## 1. Página de familia (`docs/v0/<familia>.rst`)

Es el padre. Va en `docs/v0.rst` y en el árbol lateral.

```
Título
======

.. list-table::            <- SIEMPRE: Vendor docs + Specification
    :header-rows: 0
    :widths: 18 82

    * - **Vendor docs**
      - https://advertising.amazon.com/API/docs/en-us/<familia>
    * - **Specification**
      - https://<host>.cloudfront.net/openapi/en-us/dest/<Spec>_prod_3p.json

<Uno o dos párrafos: qué es la familia y qué ramas tiene.>

.. list-table::            <- tabla de secciones del árbol del vendedor
    :header-rows: 1
    :widths: 34 22 44

    * - Section of the vendor tree
      - In this library
      - Page
    * - <Sección>
      - yes
      - :doc:`<Sección> <../api/<pagina>>`

.. toctree::               <- VISIBLE, para que el sidebar muestre los hijos
    :maxdepth: 1
    :hidden:

    <Sección> <../api/<pagina>>

.. note::                  <- opcional: hechos medidos, por rama
```

Reglas: la tabla vendor/spec va **arriba y visible**. El toctree va **oculto**
pero presente, o los hijos no aparecen en el árbol.

## 2. Página de rama (`docs/api/<rama>.rst`)

Una por tag del contrato cuando la familia tiene varios. Cuelga de la de familia.

```
Título
=====

.. list-table::            <- Vendor docs + Specification, también aquí
    ...

<Párrafo con lo que hay que saber. Sin listas, sin automethod, sin heading
propio dentro.>

.. toctree::               <- OCULTO: los métodos cuelgan en el sidebar
    :maxdepth: 1
    :titlesonly:
    :hidden:

    <familia>/<metodo>
```

Reglas: **sin** lista de métodos en el cuerpo, **sin** `autoclass` (republica
la clase entera en cada página), **sin** secciones extra. El toctree oculto es
obligatorio o Sphinx avisa "documento no está incluido en ningún toctree".

## 3. Página de método (`docs/api/<familia>/<metodo>.rst`)

Una por método, generada desde el docstring.

```
<metodo>
--------
.. automethod:: ad_api.api.<Clase>.<metodo>
    :no-index:
```

## Qué NO va en una página de rama

- `autoclass` con o sin `:members:`: pinta la clase completa.
- Una lista de los métodos: se solapa con el sidebar.
- Un título de sección para explicar dos ramas: va en el párrafo.
- El nombre de la otra rama como si fuese el suyo: cada rama nombra **su**
  cabecera, tal como la nombra su tag.

## Comprobación antes de dar una página por buena

1. `sphinx-build -E -b html docs __serve__` y **grep WARNING**.
2. Leer el **HTML servido** en el 8081, no el `.rst`: un build a medias
   sirve una versión vieja y el fichero parece correcto.
3. En una página de rama, contar cuántas firmas aparecen: solo las suyas.
4. En la de familia, comprobar que la tabla vendor/spec está arriba y que el
   toctree esconde los hijos pero los muestra en el sidebar.
