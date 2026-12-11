# 04 – Métricas DORA

Se midió el desempeño del flujo de publicación con GitHub Actions y GitHub Pages. El registro contiene dos publicaciones (D1 y D2); para cada una se registró la hora del commit y la hora de publicación.

| Métrica DORA | Resultado | Interpretación |
|---|---:|---|
| Frecuencia de despliegue | 2 por día | Dos publicaciones en la ventana analizada. |
| Lead time de cambios | 30 segundos (0,50 min) | Promedio de 33 s y 27 s. |
| Tasa de fallo de cambios | 0 % | Ninguna publicación registró fallo. |
| Tiempo de recuperación | No calculable | No hubo incidentes para medir recuperación. |

**Nivel observado:** élite en las tres métricas medibles, con una limitación: la muestra es de solo dos publicaciones. La recuperación no se puede clasificar sin una publicación fallida y su correspondiente corrección.

**Caso ficticio:** el ejemplo del material de práctica arroja tasa de fallo de 25 % y recuperación de 10 minutos. Se mantiene separado de los resultados reales.

**Mejora propuesta:** incorporar un smoke test automático después del despliegue para detectar fallos y registrar el momento de recuperación. La duración de Actions no sustituye el lead time, que se mide desde el commit hasta la publicación e incluye las esperas previas al workflow.

## Cómic
![Cómic de métricas DORA](./comic/comic-metricas-dora.png)

Evidencias: `evidencias/datos/despliegues.csv`, workflows `deploy.yml` y `metricas.yml`, capturas del historial, sitio publicado e informes. El detalle de fórmulas y reflexión está en `evidencias/metricas-dora.md`.
