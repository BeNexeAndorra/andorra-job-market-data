# Datos del mercado laboral de Andorra

[English](README.md) · [Català](README.ca.md) · **Español** · [Français](README.fr.md)

Estadísticas abiertas y actualizadas cada día sobre las ofertas de empleo en Andorra: cuántas hay activas, en qué sectores y parroquias, y qué salarios se publican. Se generan a partir de los datos abiertos de [feinandorra.com](https://feinandorra.com/es/), el buscador de empleo de Andorra, que reúne sin duplicados las ofertas de empresas, del Servei d'Ocupació, de las administraciones, del BOPA y de los portales locales.

## Últimas cifras

<!-- stats:start -->
| | |
|---|---|
| Fecha | 2026-12-05 |
| Ofertas de empleo activas | 1 303 |
| Nuevas en los últimos 7 días | 173 |
| Salario bruto mensual mediano (publicado) | 1 710 € (P25 1 600 € – P75 1 980 €; 626 ofertas con salario) |
| Sectores con más ofertas | Comercio (346), Hostelería y restauración (313), Construcción y oficios (232) |
| Parroquias con más ofertas | Andorra la Vella (703), Escaldes-Engordany (147), Encamp (126) |
<!-- stats:end -->

## Archivos

| Archivo | Contenido |
|---|---|
| [`data/latest.json`](data/latest.json) | Foto completa: totales, cuartiles de salario y desglose por sector, parroquia, tipo de contrato, idioma requerido y fuente |
| [`data/by-sector.csv`](data/by-sector.csv) | Ofertas activas y salario mediano por sector |
| [`data/by-parish.csv`](data/by-parish.csv) | Ofertas activas y salario mediano por parroquia (las 7 parroquias) |
| [`data/history.csv`](data/history.csv) | Una fila por día: ofertas activas, ofertas nuevas, salario mediano y cuartiles |

Para las ofertas una a una, usa los flujos de feinandorra.com: [`ofertes.json`](https://feinandorra.com/dades/ofertes.json), [`ofertes.csv`](https://feinandorra.com/dades/ofertes.csv), [RSS](https://feinandorra.com/ofertes/feed.xml).

## Metodología

- **Actualización** diaria con una GitHub Action ([`scripts/update.py`](scripts/update.py), solo biblioteca estándar de Python).
- **Oferta activa**: publicada ahora mismo en feinandorra.com. Las cerradas, retiradas y caducadas se eliminan en origen; las duplicadas entre fuentes se unifican.
- **Salario**: bruto mensual en euros, solo de las ofertas que lo publican (los salarios anuales se dividen entre 12). La mediana y los cuartiles se calculan solo sobre esas ofertas.
- **Nuevas en los últimos 7 días**: ofertas con fecha de publicación dentro de los 7 días anteriores a la actualización.
- Metodología completa: [feinandorra.com/es/dades](https://feinandorra.com/es/dades/#metodologia).

## Licencia y cita

Datos: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Código: [MIT](LICENSE). Hay que citar **FeinAndorra (feinandorra.com)**, por ejemplo:

> Fuente: FeinAndorra, *Datos del mercado laboral de Andorra*, feinandorra.com, consultado el AAAA-MM-DD.

## Quiénes somos

[feinandorra.com](https://feinandorra.com/es/) es un buscador de empleo gratuito para Andorra, en catalán, castellano y francés, de BeNexe S.L. (Andorra la Vella). Contacto: hola@feinandorra.com.
