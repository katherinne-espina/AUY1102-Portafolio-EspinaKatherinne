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

## Análisis técnico del pipeline CI/CD

La implementación permitió comprender cómo la integración y entrega continua automatizan tareas de validación y publicación, reduciendo la intervención manual durante el ciclo de desarrollo.

### Etapas del proceso

- **Desarrollo:** se realizan modificaciones en una rama de trabajo.
- **Integración:** se solicita incorporar los cambios mediante un Pull Request.
- **Validación automática:** GitHub Actions ejecuta el workflow configurado.
- **Corrección:** ante un error de sintaxis o configuración YAML, se revisa el archivo y se corrige su estructura.
- **Verificación:** se comprueba que la ejecución finalice correctamente y que el sitio se encuentre publicado.

### Incidencia técnica

Durante la implementación se presentó un error asociado a la configuración YAML del workflow, que impedía su ejecución correcta. Se revisó la estructura del archivo, se corrigió la configuración y se realizó una nueva ejecución.

Esta experiencia permitió identificar la importancia de mantener una sintaxis válida y revisar los registros de GitHub Actions para localizar errores.

### Evidencias de validación

Las evidencias incorporadas permiten respaldar las distintas etapas del proceso:

- Historial de ejecuciones de GitHub Actions.
- Pull Request utilizado para integrar los cambios.
- Sitio publicado después de la validación.
- Archivos de configuración, código y pruebas.

## Comparación técnica: corrección del workflow YAML

### Problema identificado

Al revisar el archivo `pipeline-con-error.yml`, se identificó una declaración duplicada del job `despliegue` y una indentación incorrecta de la propiedad `needs`. Estos problemas afectaban la estructura del workflow y podían impedir su correcta interpretación.

### Corrección aplicada

Se comparó la versión inicial con `pipeline.yml` y se verificaron los siguientes cambios:

- Se eliminó la declaración duplicada del job `despliegue`.
- Se corrigió la ubicación de la propiedad `needs`.
- Se estableció que el despliegue dependa de la finalización de los jobs `pruebas` y `seguridad`.
- Se mantuvo la condición para evitar el despliegue durante eventos de Pull Request.

### Resultado y aprendizaje

La comparación permitió reconocer que YAML depende de una estructura e indentación consistentes. Una diferencia pequeña en la jerarquía puede afectar la ejecución completa del pipeline.

La experiencia reforzó la importancia de revisar los archivos de configuración, analizar los registros de GitHub Actions y conservar evidencia de las versiones con error y corregida.

### Conclusión

La práctica permitió aplicar un flujo de integración y entrega continua, reconocer errores de configuración y comprobar la importancia de automatizar las validaciones. GitHub Actions facilitó el seguimiento de las ejecuciones y la identificación de problemas durante el proceso de entrega.

