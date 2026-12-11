# 02 – Evaluación parcial 3: integración y entrega continua

## Objetivo
Implementar y validar un flujo CI/CD que automatiza la verificación del proyecto y la publicación del sitio. El pipeline integra pruebas, validaciones de código y despliegue.

## Flujo desarrollado
1. Se modifica el código en una rama de trabajo.
2. Se crea un pull request hacia la rama principal.
3. GitHub Actions ejecuta los controles configurados.
4. Un error de sintaxis/configuración YAML impide iniciar correctamente el workflow.
5. Se corrige la configuración y se vuelve a ejecutar el proceso.
6. Tras la validación, se integra el cambio y se comprueba el sitio publicado.

## Incidencia y solución
Se documentó una ejecución fallida por una configuración YAML incorrecta. Se corrigió la estructura del archivo y se obtuvo una ejecución exitosa. Las capturas muestran historial de Actions, el pull request y el sitio publicado.

## Cómic
![Cómic de Evaluación 3](./comic/comic-evaluacion-3.png)

Las capturas están en `evidencias/capturas/`; los archivos de configuración, calculadora y pruebas están en `evidencias/codigo/`.
