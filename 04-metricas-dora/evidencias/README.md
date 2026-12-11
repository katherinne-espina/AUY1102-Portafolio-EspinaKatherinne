# Índice de evidencias – Métricas DORA

Esta carpeta reúne los archivos utilizados para respaldar el análisis de las cuatro métricas DORA de la práctica.

## 1. Capturas de pantalla

| Archivo | Descripción |
|---|---|
| `00-actions-historial.png` | Historial de ejecuciones de GitHub Actions. |
| `01a-sitio-version-1-reserva-confirmada.png` | Comprobación funcional de la primera versión publicada. |
| `01b-d1-summary-registro.png` | Resumen de la primera publicación (D1). |
| `02a-sitio-version-2-reserva-confirmada.png` | Comprobación funcional de la segunda versión publicada. |
| `02b-d2-summary-registro.png` | Resumen de la segunda publicación (D2). |
| `03a-informe-datos-reales.png` | Resultados calculados con los registros reales. |
| `03b-informe-caso-ficticio.png` | Ejemplo complementario con datos ficticios. |

## 2. Código y automatización

Ubicación: `codigo/`

- `deploy.yml`: workflow encargado del proceso de publicación.
- `metricas.yml`: workflow relacionado con el registro y análisis de las métricas.
- `record_deployment-unidadIIICICD.py`: script utilizado para registrar información de los despliegues.

## 3. Registros de datos

Ubicación: `datos/`

- `despliegues.csv`: contiene los dos registros reales utilizados para calcular las métricas DORA.
- `despliegues-unidadIIICICD.csv`: archivo complementario de datos de la práctica original.

## 4. Informe y cálculos

- `metricas-dora.md`: contiene las tablas, fórmulas, cálculos, interpretación de resultados, caso ficticio y respuestas de la actividad.

## 5. Relación con las métricas DORA

Las evidencias permiten respaldar:

- **Frecuencia de despliegue:** registros de las publicaciones D1 y D2.
- **Lead time de cambios:** comparación entre la hora del commit y la hora de publicación.
- **Tasa de fallo de cambios:** resultado de las publicaciones registradas.
- **Tiempo de recuperación:** explicación de por qué no fue calculable con los datos reales y demostración mediante el caso ficticio.

Las capturas, archivos de configuración y registros se complementan para mantener la trazabilidad del análisis.