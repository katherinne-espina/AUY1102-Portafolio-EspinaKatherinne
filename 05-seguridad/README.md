# 05 – Seguridad en el pipeline (Guía 3.2.4)

## Objetivo
Integrar controles de seguridad al pipeline para detectar vulnerabilidades antes de fusionar cambios en la rama principal.

## Controles y resultados observados

| Control | Resultado |
|---|---|
| Dependabot alerts | 79 alertas: 5 críticas, 43 altas, 26 medias y 5 bajas. |
| Code scanning / CodeQL | 2 alertas existentes: Code injection (Critical) y Clear-text logging (High). |
| Secret scanning | Habilitado; Push protection activada. |
| Ruleset | `proteccion-master`, con resultados CodeQL requeridos y umbral `All`. |

## Vulnerabilidad y corrección
Se probó un endpoint que reflejaba directamente un parámetro del usuario dentro de HTML. CodeQL detectó Reflected XSS de severidad High y el pull request quedó bloqueado. La corrección respondió JSON en lugar de construir HTML con la entrada del usuario. Luego la alerta pasó a Fixed y el pull request quedó habilitado para fusionarse.

## Experimentos de pipeline
Se comparó la ejecución paralela de jobs con dependencias mediante `needs`. Cuando Lint falló, los jobs dependientes quedaron como skipped. También se probó `continue-on-error` para tratar el lint como advertencia y observar los demás controles.

## Cómic
![Cómic de seguridad](./comic/comic-seguridad.png)

Evidencias: capturas de controles habilitados, alertas, ruleset, pull request bloqueado, corrección y ejecución final. Los ejemplos de código y respuestas están en `evidencias/codigo/` y `evidencias/respuestas-analisis.md`.
