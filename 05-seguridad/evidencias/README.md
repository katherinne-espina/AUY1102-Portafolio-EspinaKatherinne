# 05 – Seguridad en el pipeline (Guía 3.2.4)

## 1. Objetivo

Integrar controles de seguridad al ciclo de integración y entrega continua (CI/CD), con el propósito de detectar vulnerabilidades, evitar la exposición de información sensible y bloquear cambios que no cumplan las condiciones de seguridad antes de fusionarse en la rama principal.

## 2. Controles de seguridad implementados

| Control | Resultado observado |
|---|---|
| Dependabot | 79 alertas: 5 críticas, 43 altas, 26 medias y 5 bajas. |
| Code Scanning / CodeQL | 2 alertas existentes: Code injection (Critical) y Clear-text logging (High). |
| Secret Scanning | Habilitado. |
| Push Protection | Activada para prevenir la publicación de secretos detectados. |
| Ruleset | `proteccion-master`, con resultados de CodeQL requeridos y umbral `All`. |

Estos controles permiten identificar riesgos en dependencias, código fuente y posibles filtraciones de credenciales.

**Importante:** Las alertas registradas corresponden a los resultados observados durante el ejercicio. No se afirma que todas las vulnerabilidades del repositorio hayan sido corregidas.

## 3. Detección y corrección de vulnerabilidad XSS

Durante las pruebas se evaluó un endpoint que reflejaba directamente un parámetro proporcionado por el usuario dentro de una respuesta HTML.

Esta implementación representaba un riesgo de Cross-Site Scripting (XSS), porque permitía incorporar contenido no confiable en la respuesta.

### Problema detectado

- Se identificó una vulnerabilidad de tipo Reflected XSS.
- CodeQL detectó la alerta con severidad High.
- El pull request quedó bloqueado por las validaciones de seguridad.

### Acción correctiva

Se modificó el servicio para responder mediante JSON, evitando construir contenido HTML directamente con la entrada del usuario.

### Resultado

- La alerta XSS pasó a estado Fixed.
- Los controles del pull request finalizaron satisfactoriamente.
- El cambio quedó habilitado para su integración.

Los archivos `saludo-service-vulnerable.ts` y `saludo-service-corregido.ts` permiten comparar ambas implementaciones.

## 4. Experimentos de ejecución del pipeline

Se realizaron pruebas para comprender el comportamiento de los trabajos del pipeline y sus dependencias.

### Ejecución paralela

Se evaluó la ejecución de distintos trabajos en paralelo para observar su comportamiento y resultado.

### Dependencias mediante needs

Se probó la utilización de `needs` para establecer dependencias entre trabajos. Cuando el trabajo de Lint falló, los trabajos dependientes quedaron en estado `skipped`.

### Uso de continue-on-error

También se probó `continue-on-error` para permitir que el pipeline continuara ante un fallo de Lint, tratando el resultado como una advertencia y observando la ejecución de los demás controles.

## 5. Evidencias

Las capturas y archivos del ejercicio se encuentran organizados en:

- `evidencias/README.md`: índice y descripción de las capturas.
- `evidencias/codigo/`: ejemplos de código vulnerable, corregido y configuración de CodeQL.
- `evidencias/respuestas-analisis.md`: desarrollo del análisis de seguridad.

Las capturas documentan la configuración de controles, alertas, protección de ramas, pull request bloqueado, corrección y ejecución final.

## 6. Aprendizajes

- La seguridad debe incorporarse desde las primeras etapas del ciclo de desarrollo.
- El análisis estático permite identificar vulnerabilidades antes de integrar cambios.
- La protección de ramas ayuda a impedir la incorporación de código que no cumple los controles establecidos.
- Las dependencias entre trabajos permiten controlar el orden y las condiciones de ejecución.
- Las alertas deben analizarse y priorizarse según su severidad y contexto.

## 7. Conclusión

La práctica permitió comprobar cómo GitHub incorpora controles de seguridad al flujo de CI/CD mediante Dependabot, CodeQL, Secret Scanning, Push Protection y reglas de protección.

La prueba de XSS mostró la importancia de detectar y corregir vulnerabilidades antes de integrar cambios en la rama principal. Además, los experimentos permitieron comprender cómo los resultados de los trabajos afectan la continuidad del pipeline.

## 8. Cómic

![Cómic de seguridad](./comic/comic-seguridad.png)

---

**Uso de inteligencia artificial:** Se utilizó ChatGPT como apoyo para organizar, redactar y revisar la documentación del portafolio. Las evidencias y resultados corresponden al trabajo desarrollado en la práctica.