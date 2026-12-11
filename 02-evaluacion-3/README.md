# 02 â€“ EvaluaciÃ³n parcial 3: integraciÃ³n y entrega continua

## Objetivo
Implementar y validar un flujo CI/CD que automatiza la verificaciÃ³n del proyecto y la publicaciÃ³n del sitio. El pipeline integra pruebas, validaciones de cÃ³digo y despliegue.

## Flujo desarrollado
1. Se modifica el cÃ³digo en una rama de trabajo.
2. Se crea un pull request hacia la rama principal.
3. GitHub Actions ejecuta los controles configurados.
4. Un error de sintaxis/configuraciÃ³n YAML impide iniciar correctamente el workflow.
5. Se corrige la configuraciÃ³n y se vuelve a ejecutar el proceso.
6. Tras la validaciÃ³n, se integra el cambio y se comprueba el sitio publicado.

## Incidencia y soluciÃ³n
Se documentÃ³ una ejecuciÃ³n fallida por una configuraciÃ³n YAML incorrecta. Se corrigiÃ³ la estructura del archivo y se obtuvo una ejecuciÃ³n exitosa. Las capturas muestran historial de Actions, el pull request y el sitio publicado.

## CÃ³mic
![CÃ³mic de EvaluaciÃ³n 3](./comic/El despliegue que no arrancaba.png)

Las capturas estÃ¡n en `evidencias/capturas/`; los archivos de configuraciÃ³n, calculadora y pruebas estÃ¡n en `evidencias/codigo/`.

## AnÃ¡lisis tÃ©cnico del pipeline CI/CD

La implementaciÃ³n permitiÃ³ comprender cÃ³mo la integraciÃ³n y entrega continua automatizan tareas de validaciÃ³n y publicaciÃ³n, reduciendo la intervenciÃ³n manual durante el ciclo de desarrollo.

### Etapas del proceso

- **Desarrollo:** se realizan modificaciones en una rama de trabajo.
- **IntegraciÃ³n:** se solicita incorporar los cambios mediante un Pull Request.
- **ValidaciÃ³n automÃ¡tica:** GitHub Actions ejecuta el workflow configurado.
- **CorrecciÃ³n:** ante un error de sintaxis o configuraciÃ³n YAML, se revisa el archivo y se corrige su estructura.
- **VerificaciÃ³n:** se comprueba que la ejecuciÃ³n finalice correctamente y que el sitio se encuentre publicado.

### Incidencia tÃ©cnica

Durante la implementaciÃ³n se presentÃ³ un error asociado a la configuraciÃ³n YAML del workflow, que impedÃ­a su ejecuciÃ³n correcta. Se revisÃ³ la estructura del archivo, se corrigiÃ³ la configuraciÃ³n y se realizÃ³ una nueva ejecuciÃ³n.

Esta experiencia permitiÃ³ identificar la importancia de mantener una sintaxis vÃ¡lida y revisar los registros de GitHub Actions para localizar errores.

### Evidencias de validaciÃ³n

Las evidencias incorporadas permiten respaldar las distintas etapas del proceso:

- Historial de ejecuciones de GitHub Actions.
- Pull Request utilizado para integrar los cambios.
- Sitio publicado despuÃ©s de la validaciÃ³n.
- Archivos de configuraciÃ³n, cÃ³digo y pruebas.

## ComparaciÃ³n tÃ©cnica: correcciÃ³n del workflow YAML

### Problema identificado

Al revisar el archivo `pipeline-con-error.yml`, se identificÃ³ una declaraciÃ³n duplicada del job `despliegue` y una indentaciÃ³n incorrecta de la propiedad `needs`. Estos problemas afectaban la estructura del workflow y podÃ­an impedir su correcta interpretaciÃ³n.

### CorrecciÃ³n aplicada

Se comparÃ³ la versiÃ³n inicial con `pipeline.yml` y se verificaron los siguientes cambios:

- Se eliminÃ³ la declaraciÃ³n duplicada del job `despliegue`.
- Se corrigiÃ³ la ubicaciÃ³n de la propiedad `needs`.
- Se estableciÃ³ que el despliegue dependa de la finalizaciÃ³n de los jobs `pruebas` y `seguridad`.
- Se mantuvo la condiciÃ³n para evitar el despliegue durante eventos de Pull Request.

### Resultado y aprendizaje

La comparaciÃ³n permitiÃ³ reconocer que YAML depende de una estructura e indentaciÃ³n consistentes. Una diferencia pequeÃ±a en la jerarquÃ­a puede afectar la ejecuciÃ³n completa del pipeline.

La experiencia reforzÃ³ la importancia de revisar los archivos de configuraciÃ³n, analizar los registros de GitHub Actions y conservar evidencia de las versiones con error y corregida.

### ConclusiÃ³n

La prÃ¡ctica permitiÃ³ aplicar un flujo de integraciÃ³n y entrega continua, reconocer errores de configuraciÃ³n y comprobar la importancia de automatizar las validaciones. GitHub Actions facilitÃ³ el seguimiento de las ejecuciones y la identificaciÃ³n de problemas durante el proceso de entrega.


