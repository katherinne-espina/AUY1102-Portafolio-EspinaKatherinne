# Integración del portafolio en un solo repositorio

El repositorio reúne las cinco prácticas indicadas en la pauta AUY1102. Se integraron archivos del proyecto `unidadIIICICD` como material técnico complementario, sin copiar su carpeta `.git`; el repositorio final debe tener un único historial Git en la raíz.

## Workflow activo

El workflow activo del portafolio está en `.github/workflows/ci.yml`. Los workflows de prácticas guardados dentro de `evidencias/codigo/` son material de respaldo y no se ejecutan automáticamente desde esas subcarpetas.

## Verificaciones pendientes antes de publicar

- Revisar en GitHub que el nombre del repositorio sea `AUY1102-Portafolio-EspinaKatherinne` y que sea público.
- Confirmar que todas las capturas, informes, enlaces, resultados y métricas correspondan a evidencias propias o a trabajos grupales en los que la estudiante participó.
- Configurar y ejecutar el workflow raíz después de subir el contenido.
- Crear cinco ramas de práctica, fusionarlas mediante pull requests, completar al menos 15 commits y crear el tag `v1.0.0` según la pauta.
- No subir tokens, contraseñas ni archivos `.env`.

La carpeta contiene los archivos del portafolio; no incluye una carpeta `.git` ni crea/publica el repositorio remoto.
