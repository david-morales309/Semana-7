# API Optimizada - Semana 7

Proyecto FastAPI optimizado para prácticas de caching, optimización de base de datos, middleware y monitoreo (Tipo C: Servicios de Usuario).

## Estructura
- app/
  - cache/
  - middleware/
  - models/
  - routes/
- monitoring/
- tests/
- docs/

## Instrucciones
Sigue las prácticas y adapta cada técnica al tipo C según la ficha 3147247.

## Entregables
- Redis Cache implementado
- Base de datos optimizada
- Middleware funcional
- Sistema de monitoreo
- Reporte de performance
- Código documentado

## Cómo ejecutar
1. Instala dependencias: `pip install -r requirements.txt`
2. Inicia Redis localmente
3. Ejecuta la app: `uvicorn app.main:app --reload`
4. Accede a `/metrics` para ver métricas
