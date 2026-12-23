# Informe de despliegue de Sonic Ledger

Fecha de comprobación: 19 de noviembre de 2026 (America/La_Paz).

## Estado comprobado

Trabajo en curso. Este informe distingue recursos creados de funcionalidades verificadas; no acredita un despliegue completo.

- Repositorio: https://github.com/maddieflores/SONIC-LEDGER-Proyecto-Grupal
- `git ls-remote --heads origin` confirmó `main` y `develop` en `8b90a3efe9b0ccdaa32c47537d2dfaebf64a2fa7`.
- Checkout local: `develop`. La carpeta de manuales preexistente y no versionada no se incluye automáticamente en la publicación.
- Neon: proyecto **Sonic Ledger**, ID `soft-tooth-06779647`, rama `production`, ID `br-green-glade-bd2au06b`, PostgreSQL 18, AWS Ohio, plan Free. Creación confirmada en consola. El proyecto preexistente MobileLock-DB se conservó.
- Render: Web Service **sonic-ledger-api**, ID `srv-dbv8mqm7bikc73ftfrag`, Free, 512 MB, 0.1 CPU. Primer despliegue `dep-dbv8mre7bikc73ftfssg` iniciado desde `main`, commit `8b90a3e`. Aún pendiente de comprobar arranque y migraciones.
- Frontend público, APK e inferencia pública: pendientes de verificación.

## Auditoría del código

| Componente | Código real | Tecnología y observaciones |
|---|---|---|
| Web | `frontend/`, `shared/` | React 19, Vite, React Router; requiere acceso al directorio compartido al compilar |
| Backend | `backend/src/` | NestJS 12 ESM, TypeORM, PostgreSQL; puerto configurable y escucha en 0.0.0.0 |
| Móvil | `mobile/`, `shared/` | Expo SDK 58, React Native 0.88, Expo Router; perfil preview de EAS ya existente genera APK |
| Esquema | `backend/src/migrations/` | 15 migraciones TypeORM; `synchronize: false`; no reset ni drop ejecutados |
| Recomendador musical usado por clientes | `backend/src/recommendations/` | Puntuación determinista explicable con géneros, favoritos, historial, omisiones y diversidad; consulta catálogo local y Audius. No llama al servicio Python |
| Recomendador de conciertos | `backend/src/conciertos/recomendaciones.service.ts` | Afinidad por señales del usuario y conciertos disponibles |
| DJ AI usado por clientes | `backend/src/dj/` | OllamaAdapter exige loopback y Liquid AI LFM2.5 1.2B Instruct Q4_K_M; comprueba metadatos del modelo. No admite directamente una API LLM remota |
| Servicio IA adicional | `ia/app/main.py` | FastAPI, TF-IDF y similitud coseno; `/dj/session` usa Ollama aparte. Su health no verifica el modelo Ollama. No confundirlo con el DJ de NestJS |
| Multimedia | servicios artist, songs, releases, conciertos y catalog | Carpetas `backend/uploads/`; lectura y streaming HTTP con rangos. Varias cargas están bloqueadas expresamente en producción. Requiere almacenamiento persistente antes de habilitarlas |
| Autenticación | `backend/src/auth/` | JWT HS256, RBAC, cookie HttpOnly web; cookie SameSite strict y ruta /api/auth. Evaluar web/API en mismo origen mediante proxy antes de validar sesión |
| Pagos | `backend/src/ticketing/`, `sandbox-gateway/` | MockPaymentProvider identifica pagos ficticios; el simulador Sandbox tiene prohibición explícita en NODE_ENV production. No son cobros reales |
| Tiempo real/chat | búsqueda de código | Dependencias Socket.IO instaladas, sin gateway WebSocket ni módulo de chat identificado. No se acredita funcionalidad por tener la dependencia |

## Comandos verificados y configuración de Render

Backend: directorio raíz `backend`; build `npm ci --include=dev && npm run build`; start `node node_modules/typeorm/cli.js migration:run -d dist/data-source.js && node dist/main.js`.

El compilador usa `backend/tsconfig.build.json`, produce `backend/dist/main.js` y `dist/data-source.js`. No fue necesario cambiar las rutas de salida.

Web: desde la raíz del monorepo, `npm --prefix frontend ci --include=dev && npm --prefix frontend run build`; salida `frontend/dist`. Configurar fallback SPA después de las reglas de API, conservando `shared/` disponible.

Móvil: en `mobile`, `npm run typecheck`, `npm run lint`; `npx eas-cli@latest build -p android --profile preview` únicamente después de autenticar la CLI, asociar el proyecto existente y configurar la URL pública. No se ha publicado en tiendas.

Python: desde `ia`, `.venv/Scripts/python.exe -m pytest tests -q`; para hosting Linux, instalar `requirements.lock.txt` y arrancar `uvicorn app.main:app --host 0.0.0.0 --port "$PORT"`.

## Variables (solo nombres)

Backend: `PORT`, `NODE_ENV`, `NODE_VERSION`, `DATABASE_URL`, `JWT_SECRET`, `CORS_ORIGINS`, `AI_URL`, `OLLAMA_URL`, `OLLAMA_MODEL`, `OLLAMA_TIMEOUT_MS`, `OLLAMA_CONTEXT`, `PASSWORD_RESET_MAIL_MODE`, `PASSWORD_RESET_URL`, `AUDIUS_BASE_URL`, `AUDIUS_APP_NAME`, `AUDIUS_TIMEOUT_MS`, `AUDIUS_API_KEY`, `SANDBOX_GATEWAY_ENABLED`, `SANDBOX_MERCHANT_ID`, `SANDBOX_API_KEY`, `SANDBOX_WEBHOOK_SECRET`.

Web: `VITE_API_URL`. Móvil: `EXPO_PUBLIC_API_URL`. Python: `OLLAMA_URL`, `OLLAMA_MODEL`.

No copiar valores de credenciales a este informe ni al repositorio. DATABASE_URL se transfirió desde el control de conexión de Neon al campo privado de Render. JWT_SECRET se genera en Render.

## Validación local

| Comprobación | Resultado | Alcance |
|---|---|---|
| Build backend y web (`npm run build`) | Funciona | Compilación local; no acredita arranque público |
| Backend Vitest, excluyendo concurrency.e2e | Funciona | 22 archivos pasaron, 3 omitidos; 189 pruebas pasaron, 16 omitidas. Fuera del sandbox por bloqueo EACCES de conexiones HTTP locales |
| Suite concurrency PostgreSQL | No probado | No se ejecutó contra Neon; escribe datos de prueba y necesita una base de pruebas aislada |
| TypeScript móvil | Funciona | Sin errores de tipos |
| Lint móvil | Falla | 12 errores react-hooks/set-state-in-effect y 9 advertencias preexistentes |
| Lint backend/web | Funciona con advertencias | Retorno 0; advertencias preexistentes |
| Python IA | Pendiente | La primera invocación desde raíz falló por ruta de importación; ejecución desde ia en curso |

## Pruebas integrales públicas

| Funcionalidad | Estado | Evidencia/error/corrección |
|---|---|---|
| Registro e inicio de sesión | No probado | Pendiente de API pública y cookies web |
| Roles y permisos | No probado | Pruebas locales incluidas; falta verificación pública |
| Perfil | No probado | Pendiente |
| Catálogo y streaming | No probado | Pendiente de catálogo real y disponibilidad de audio; no se migró contenido privado |
| Playlists, biblioteca y favoritos | No probado | Pendiente |
| Recomendaciones musicales | No probado | Motor NestJS identificado y cubierto en pruebas locales; falta solicitud pública |
| DJ AI | No probado | Modelo local requerido; aún sin alojamiento público del modelo |
| Publicaciones y chat | No probado | Sin gateway/chat identificado en la auditoría |
| Conciertos y recomendaciones | No probado | Pendiente |
| Pagos de prueba, entradas y QR | No probado | Provider ficticio identificado, sandbox bloqueado en producción |
| Notificaciones | No probado | Dependencia Expo no acredita entrega de notificaciones |
| Paneles web | No probado | Pantallas presentes; falta validación pública por rol |
| APK y conexión móvil | No probado | Aún sin build ni instalación comprobados |

## Límites y costos

No se autorizaron ni activaron planes de pago. Neon confirma Free en consola; Render se creó seleccionando $0/mes. Cuotas y facturación existentes de la cuenta aún pendientes de revisión completa.

Render Free comparte 750 horas por workspace al mes, suspende por inactividad, pierde archivos locales y no admite disco persistente ni shell. Dos servicios permanentemente activos excederían 750 horas. Fuentes: https://render.com/docs/free y https://render.com/docs/redirects-rewrites.

Neon publica Free con 100 CU-h por proyecto/mes y 1 GB por proyecto a la fecha consultada: https://neon.com/pricing. Confirmar consumo en la consola de la cuenta.

DJ AI necesita el archivo real del modelo y memoria adicional para runtime/contexto: 512 MB no es una configuración viable confirmada. No se eliminó ni sustituyó su inferencia. Alternativas pendientes de evaluar: host existente con RAM suficiente y endpoint autenticado, o cómputo de pago autorizado; este último requeriría aprobación antes de contratar. El adaptador actual exige que Ollama comparta loopback con NestJS.

## Actualización de producción y pendientes

Desarrollar en `develop`, ejecutar build y pruebas, revisar diff y secretos, abrir PR hacia `main` y desplegar únicamente el commit integrado. Con repositorio público conectado sin Git Provider, revisar y activar despliegue manual; no asumir auto-deploy. Migraciones se ejecutan antes de iniciar y el comando se detiene si fallan. Conservar datos y hacer respaldo antes de cambios de esquema.

Pendientes inmediatos: confirmar logs/migraciones, rotar JWT antes de validación final, crear web y configurar proxy/cookies, comprobar salud, preparar almacenamiento persistente, desplegar Python si corresponde, resolver hosting real de Ollama, autenticar EAS mediante flujo oficial y reutilizar el proyecto del equipo maddiemfs-team, compilar APK y probar instalación.

La revisión automática impidió consultar una credencial almacenada mediante git credential y abrir importación .env de Render; no se eludieron esos rechazos. Se continuó con repositorio público y configuración individual en Render.
