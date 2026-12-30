# Plan del laboratorio 2

## Objetivo
Fijar con pruebas de caracterización el comportamiento actual de la API de citas antes de refactorizarla.

## Pasos
1. Leer el código del servicio de citas e identificar sus rutas.
2. Añadir pruebas que describan lo que el sistema hace hoy, aunque haya fallos.
3. Ejecutar la suite con PostgreSQL y Mailpit en marcha.
4. Abrir un PR por cada bloque de trabajo y pedir revisión.

## Riesgos
- Las pruebas necesitan Docker (PostgreSQL y Mailpit) para ejecutarse.
- Una prueba que fije un fallo debe quedar documentada como tal.
