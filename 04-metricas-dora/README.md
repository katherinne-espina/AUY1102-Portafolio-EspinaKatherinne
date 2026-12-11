
# 04 – Métricas DORA

## Objetivo

Medir el desempeño del proceso de publicación mediante GitHub Actions y GitHub Pages, aplicando las cuatro métricas DORA: frecuencia de despliegue, lead time de cambios, tasa de fallo de cambios y tiempo de recuperación.

## 1. Metodología

Se analizaron dos publicaciones reales, identificadas como D1 y D2. Para cada una se registraron el identificador de ejecución, el commit, la hora de publicación y el resultado del proceso.

La ventana de observación considerada fue de un día. Para calcular los tiempos se normalizaron las marcas horarias, considerando que los registros contenían zonas horarias diferentes.

## 2. Resultados de las métricas DORA

| Métrica DORA | Resultado | Interpretación |
|---|---:|---|
| Frecuencia de despliegue | 2 por día | Dos publicaciones efectivas durante la ventana analizada. |
| Lead time de cambios | 30 segundos | Promedio de 33 segundos en D1 y 27 segundos en D2. |
| Tasa de fallo de cambios | 0 % | Ninguna de las dos publicaciones registró fallos. |
| Tiempo de recuperación | No calculable | No se registraron incidentes que requirieran una publicación correctiva. |

### Interpretación de los resultados

- **Frecuencia de despliegue:** se realizaron dos publicaciones efectivas durante el día analizado.
- **Lead time de cambios:** D1 registró 33 segundos y D2 registró 27 segundos. El promedio fue de 30 segundos.
- **Tasa de fallo de cambios:** ambas publicaciones finalizaron sin fallos registrados, obteniendo un resultado observado de 0 %.
- **Tiempo de recuperación:** no fue posible calcularlo porque no existieron publicaciones fallidas que requirieran una corrección.

Según los rangos de referencia utilizados en la práctica, las tres métricas medibles se ubicaron en el nivel élite. Sin embargo, esta clasificación representa únicamente los resultados observados en dos publicaciones y no permite afirmar que el equipo mantenga ese rendimiento de forma sostenida.

## 3. Limitaciones de la medición

Los resultados corresponden a dos publicaciones realizadas durante una actividad académica. Por lo tanto, representan una muestra limitada del comportamiento del proceso de entrega.

Además, la ausencia de fallos registrados no garantiza que el sitio esté libre de errores. La comprobación funcional de la reserva se realizó manualmente, por lo que sería conveniente automatizar esta validación.

Es importante distinguir el lead time de la duración del workflow. El primero mide el tiempo transcurrido desde el commit hasta la publicación e incluye posibles esperas previas a la ejecución. La duración de GitHub Actions mide solamente el tiempo de ejecución del proceso automatizado.

## 4. Caso ficticio

Como complemento, se utilizó el caso ficticio del material de práctica para demostrar el cálculo de las métricas que no pudieron obtenerse con los datos reales.

| Métrica | Resultado |
|---|---:|
| Frecuencia de despliegue | 4 por día |
| Lead time promedio | 4,5 minutos |
| Tasa de fallo de cambios | 25 % |
| Tiempo de recuperación | 10 minutos |

En este escenario, una publicación produjo un incidente y una publicación posterior permitió corregirlo. Por esta razón, el caso ficticio permite calcular el tiempo de recuperación, a diferencia de los registros reales de la práctica.

Estos datos se presentan únicamente con fines académicos y no se mezclan con los resultados reales del equipo.

## 5. Propuesta de mejora

Se propone incorporar un *smoke test* automático después del despliegue. Esta verificación debería comprobar que el sitio responde correctamente y que la funcionalidad de reserva continúa operativa.

Si la prueba falla, el workflow debería registrar el incidente y permitir asociar una publicación correctiva. De esta manera, será posible calcular la tasa de fallos y el tiempo de recuperación utilizando datos verificables.

Para comprobar la efectividad de esta mejora, se recomienda comparar los resultados de varias semanas antes y después de implementar la validación automática.

## 6. Conclusión

La práctica permitió aplicar las cuatro métricas DORA y comprender su utilidad para evaluar el desempeño del proceso de entrega de software.

Los resultados obtenidos mostraron dos publicaciones exitosas, un lead time promedio de 30 segundos y una tasa de fallos registrada de 0 %. El tiempo de recuperación no pudo calcularse debido a la ausencia de incidentes.

Finalmente, se identificó la importancia de complementar las métricas con pruebas automatizadas posteriores al despliegue, ya que estas permiten detectar errores, mejorar la confiabilidad de las publicaciones y obtener indicadores más representativos del proceso.

## Cómic

![Cómic de métricas DORA](./comic/comic-metricas-dora.png)

## Evidencias

Las evidencias de esta práctica se encuentran en la carpeta `evidencias/` e incluyen:

- Registro de las publicaciones en `datos/despliegues.csv`.
- Workflows de GitHub Actions: `codigo/deploy.yml` y `codigo/metricas.yml`.
- Capturas del historial de ejecuciones.
- Capturas de las dos versiones del sitio publicado.
- Registros de las publicaciones D1 y D2.
- Informes de resultados reales y del caso ficticio.
- Desarrollo de cálculos y respuestas en `metricas-dora.md`.
