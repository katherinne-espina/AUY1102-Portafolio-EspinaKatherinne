# Índice de evidencias – Práctica 5: Seguridad

Las siguientes evidencias documentan la configuración de seguridad, la detección de vulnerabilidades, el bloqueo de cambios inseguros y la validación de las correcciones.

## 1. Configuración y controles

| Archivo | Evidencia |
|---|---|
| 00a-fork-forked-from.png | Origen del repositorio utilizado. |
| 00b-overview-enabled.png | Funciones de seguridad habilitadas. |
| 00c-dependabot-79-alertas.png | Alertas de Dependabot observadas. |
| 00d-code-scanning-2-alertas.png | Alertas detectadas mediante Code Scanning. |
| 01-umbral-any-push-protection.png | Configuración de protección de inserción de cambios. |
| 02a-ruleset-proteccion-master-activo.png | Ruleset de protección activo. |
| 02b-ruleset-codeql-all.png | Requisito de resultados de CodeQL. |

## 2. Detección y corrección de vulnerabilidad

| Archivo | Evidencia |
|---|---|
| 03-pr-checks-verde-pull-request.png | Validaciones satisfactorias del pull request. |
| 04-pr-bloqueado-merging-blocked.png | Bloqueo de integración por controles pendientes. |
| 05a-files-changed-alerta-xss.png | Cambio asociado a la alerta XSS. |
| 05b-files-changed-check-failure-xss.png | Fallo de validación durante la prueba. |
| 06a-pr-alerta-xss-fixed.png | Alerta XSS marcada como corregida. |
| 06b-pr-desbloqueado-checks-verde.png | Validaciones satisfactorias después de la corrección. |

## 3. Experimentos del pipeline

| Archivo | Evidencia |
|---|---|
| 07a-experimento-a-jobs-paralelo.png | Ejecución de trabajos en paralelo. |
| 07b-experimento-b-needs-skipped.png | Dependencias entre trabajos mediante needs. |
| 07c-anotaciones-eslint.png | Anotaciones del análisis estático. |
| 08-continue-on-error-verde.png | Ejecución utilizando continue-on-error. |
| 09a-master-merge-3-jobs-verde.png | Validación final de los tres trabajos. |
| 09b-pr-merged.png | Pull request integrado. |
| 09c-pr-merged-commits.png | Historial de commits del pull request integrado. |

## 4. Código y análisis

- `codigo/saludo-service-vulnerable.ts`: versión vulnerable utilizada en el ejercicio.
- `codigo/saludo-service-corregido.ts`: versión corregida.
- `codigo/codeql.yml`: configuración de análisis CodeQL.
- `respuestas-analisis.md`: desarrollo y respuestas del análisis de seguridad.

## 5. Resultado

Las capturas permiten seguir el proceso desde la configuración inicial de los controles hasta la detección de una vulnerabilidad, el bloqueo del cambio, la corrección y la integración final.

Las alertas de Dependabot y CodeQL se documentan como resultados observados; no se afirma que todas hayan sido resueltas.
