# Catálogo administrativo local — proyecto DevOps

Solución local para consultar documentos administrativos por categoría. Está compuesta por una API Flask y un frontend Nginx, ejecutados exclusivamente con Docker Desktop y Docker Compose.

## Requisitos

- Docker Desktop actualizado, con Docker Compose habilitado.
- Git (opcional, para clonar y versionar el proyecto).

No se requieren servicios cloud, Python ni Node instalados en el equipo para ejecutar la solución.

## Configuración inicial

1. Abra una terminal en la carpeta `s6-proyecto-devops`.
2. Cree la configuración local:

   ```bash
   cp .env.example .env
   ```

   En Windows PowerShell puede usar `Copy-Item .env.example .env`.
3. Revise las variables de `.env`: `APP_ENV`, `API_PORT`, `FRONTEND_PORT` y `CATALOG_DEFAULT_CATEGORY`. No incluya secretos en el repositorio.

## Validar y levantar

Valide la definición declarativa antes de iniciar los contenedores:

```bash
docker compose config
```

Construya las imágenes y levante los servicios en segundo plano:

```bash
docker compose up --build -d
```

El frontend estará disponible en <http://localhost:8080>. La API no publica ningún puerto al host; solo puede ser alcanzada por Nginx en la red interna `red-catalogo`.

Compruebe el estado de los servicios:

```bash
docker compose ps
docker compose logs -f
```

Espere a que ambos `healthcheck` aparezcan como `healthy`.

## Pruebas funcionales

Desde el navegador, la interfaz consulta `/health` y muestra el indicador del servicio, y consulta `/api/documentos` para presentar el catálogo. También se pueden ejecutar las rutas a través del frontend:

```bash
curl http://localhost:8080/health
curl http://localhost:8080/api/documentos
curl "http://localhost:8080/api/documentos?categoria=Protocolos"
```

Las pruebas automatizadas se ejecutan dentro de la imagen de la API:

```bash
docker compose run --rm api pytest -q
```

Estas pruebas validan `GET /health`, el catálogo completo y el filtro por categoría.

## Detener y limpiar

Detenga los contenedores sin borrar las imágenes:

```bash
docker compose down
```

Para detenerlos y eliminar también los volúmenes anónimos:

```bash
docker compose down -v
```

El catálogo se mantiene en `config/catalogo_config.json` y se monta en la API en modo lectura. La carpeta `evidencias/` está preparada para almacenar capturas o evidencias locales y se conserva mediante `.gitkeep`.

## Integración continua

El workflow `.github/workflows/ci-pipeline.yml` se ejecuta en `push` y `pull_request` hacia `main`. Valida Compose, construye ambas imágenes, ejecuta `pytest`, realiza un escaneo informativo de seguridad y muestra un despliegue local simulado sin publicar nada en servidores externos.
