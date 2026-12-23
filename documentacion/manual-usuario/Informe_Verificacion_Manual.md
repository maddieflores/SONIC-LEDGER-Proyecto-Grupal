# INFORME DE VERIFICACIÓN TÉCNICA Y AUDITORÍA DEL MANUAL DE USUARIO
## PROYECTO: SONIC LEDGER — SEMESTRE 2-2026
**Materia:** Ingeniería de Software I (INF-422) — Grupo 2  
**Docente:** Ing. Rolando Antonio Martínez Canedo  
**Institución:** Universidad Autónoma Gabriel René Moreno (UAGRM)  
**Facultad:** Facultad de Ingeniería en Ciencias de la Computación y Telecomunicaciones (FICCT)  
**Integrantes:**
- Flores Quispe Nathaly Madeline
- Huanca Chambi Samuel
- Huanca Crespo Jairo Benjamin  
**Fecha de Auditoría:** 19 de Noviembre de 2026  
**Versión Documentada:** Sonic Ledger v1.0.0 (Build de Entrega Académica Final)

---

## 1. RESUMEN EJECUTIVO

El presente informe registra el proceso de verificación técnica, inspección de código fuente y contrastación documental realizado para la confección del **Manual de Usuario Oficial de Sonic Ledger**. La auditoría se efectuó contrastando rigurosamente las dos fuentes de verdad designadas:
1. **Fuente A (Alcance Académico Planificado):** Archivo `SW1 doc proyecto grupal oficial.docx`, que compila la fundamentación, análisis de requerimientos (CU-01 a CU-21, historias de usuario HU-01 a HU-27), diseño del sistema (UML, arquitectura por capas, modelo C4) y la planificación de Sprints 0 a 3.
2. **Fuente B (Implementación Real en Código Fuente):** Inspección exhaustiva de los módulos en `frontend/` (React + Vite + TypeScript), `mobile/` (React Native + Expo SDK 58 + Expo Router), `backend/` (NestJS + TypeORM + PostgreSQL), `ia/` (Ollama + modelo Liquid AI `LiquidAI/lfm2.5-1.2b-instruct:q4_k_m`) y los registros técnicos de ejecución en `docs/`.

Conforme a las directrices de la cátedra, el manual de usuario **describe con total fidelidad las funcionalidades que se encuentran efectivamente implementadas y utilizables en la versión actual**, sin inventar interfaces, botones ni resultados ficticios, registrando de manera explícita las diferencias entre la planificación teórica y el software real.

---

## 2. PANTALLAS DOCUMENTADAS Y VERIFICADAS

### 2.1. Plataforma Web (React / Vite)
| N° | Ruta / Módulo | Pantalla / Componente | Estado en Código | Captura Real Utilizada |
|---|---|---|---|---|
| W-01 | `/` | Portada institucional y Landing interactiva (`Landing`) | Implementado y funcional | `web/acceso/01_portada_landing_web.png` |
| W-02 | `/iniciar-sesion` | Autenticación de usuarios multi-rol (`Auth`) | Implementado y funcional | `web/acceso/02_iniciar_sesion_web.png` |
| W-03 | `/registro` | Alta de nuevas cuentas de usuario (`Auth`) | Implementado y funcional | `web/acceso/03_registro_cuenta_web.png` |
| W-04 | `/recuperar-contrasena` | Solicitud y restablecimiento de contraseña (`Recovery`) | Implementado y funcional | `web/acceso/04_recuperar_contrasena_web.png` |
| W-05 | `/perfil` | Gestión de perfil y configuración de cuenta (`ProfilePage`) | Implementado y funcional | `web/acceso/05_perfil_usuario_web.png` |
| W-06 | `/inicio` | Tablero principal con carruseles y secciones (`Dashboard`) | Implementado y funcional | `web/catalogo/01_inicio_dashboard_web.png` |
| W-07 | `/explorar` | Catálogo musical global y filtros (`Catalog`) | Implementado y funcional | `web/catalogo/02_explorar_catalogo_web.png` |
| W-08 | `/explorar` (búsqueda) | Búsqueda en tiempo real por título y artista | Implementado y funcional | `web/catalogo/03_busqueda_tiempo_real_web.png` |
| W-09 | `/explorar/cancion/:id` | Modal de detalle y metadatos de canción (`SongDetail`) | Implementado y funcional | `web/catalogo/04_detalle_cancion_modal_web.png` |
| W-10 | `/reproduciendo` | Reproductor de audio de pantalla completa (`FullPlayerWeb`) | Implementado y funcional | `web/catalogo/05_reproductor_pantalla_completa_web.png` |
| W-11 | `/mi-musica` | Biblioteca personal: playlists, favoritos e historial (`UserLibrary`) | Implementado y funcional | `web/mi-musica/01_biblioteca_playlists_web.png` |
| W-12 | `/dj` | Asistente musical conversacional DJ AI (`DjPage`) | Implementado y funcional | `web/dj/01_asistente_dj_ai_web.png` |
| W-13 | `/conciertos` | Cartelera de conciertos y eventos próximos (`ConcertsPage`) | Implementado y funcional | `web/conciertos/01_cartelera_conciertos_web.png` |
| W-14 | `/mis-entradas` | Bóveda de tickets adquiridos y visualización QR (`MyTicketsPage`) | Implementado y funcional | `web/tickets/01_mis_entradas_tickets_web.png` |
| W-15 | `/estadisticas-musicales` | Analítica de reproducciones e historial de escucha (`MusicStatsPage`) | Implementado y funcional | `web/estadisticas/01_estadisticas_musicales_web.png` |
| W-16 | `/perfil-artistico` | Configuración pública de banda/solista (`ArtistProfilePage`) | Implementado y funcional | `web/artista/01_perfil_artistico_web.png` |
| W-17 | `/artista` | Panel de control para creadores musicales (`ArtistDashboard`) | Implementado y funcional | `web/artista/02_panel_control_artista.png` |
| W-18 | `/artista/publicar` | Formulario de carga de canciones y carátulas (`SongEditor`) | Implementado y funcional | `web/artista/03_publicar_cancion_audio_portada.png` |
| W-19 | `/artista/canciones` | Gestión del repertorio y estados de publicación (`ArtistSongs`) | Implementado y funcional | `web/artista/04_catalogo_canciones_artista.png` |
| W-20 | `/artista/lanzamientos` | Organización de álbumes, EPs y sencillos (`ArtistReleases`) | Implementado y funcional | `web/artista/05_gestion_lanzamientos_albumes.png` |
| W-21 | `/organizador/conciertos` | Panel de gestión de eventos, aforos y precios (`OrganizerConcertsPage`)| Implementado y funcional | `web/organizador/01_panel_organizador_conciertos.png` |

---

### 2.2. Plataforma Móvil (React Native / Expo SDK 58)
| N° | Ruta / Módulo | Pantalla / Componente | Estado en Código | Captura Real Utilizada |
|---|---|---|---|---|
| M-01 | `welcome.tsx` (Slide 1) | Bienvenida: "Encuentra tu frecuencia" (`Onboarding`) | Implementado y funcional | `movil/onboarding/01_onboarding_frecuencia.png` |
| M-02 | `welcome.tsx` (Slide 2) | Bienvenida: "Un DJ que te entiende" (`Onboarding`) | Implementado y funcional | `movil/onboarding/02_onboarding_dj_ai.png` |
| M-03 | `welcome.tsx` (Slide 3) | Bienvenida: "Del play al escenario" (`Onboarding`) | Implementado y funcional | `movil/onboarding/03_onboarding_conciertos.png` |
| M-04 | `iniciar-sesion.tsx` | Inicio de sesión móvil (`AuthScreen`) | Implementado y funcional | `movil/acceso/01_login_movil.png` |
| M-05 | `registro.tsx` | Registro de usuario móvil (`AuthScreen`) | Implementado y funcional | `movil/acceso/02_registro_movil.png` |
| M-06 | `recuperar-contrasena.tsx`| Recuperación de credenciales móvil (`RecoveryScreen`) | Implementado y funcional | `movil/acceso/03_recuperacion_contrasena_movil.png`|
| M-07 | `perfil.tsx` | Perfil del oyente móvil (`ProfileScreen`) | Implementado y funcional | `movil/perfil/01_perfil_usuario_movil.png` |
| M-08 | `onboarding.tsx` | Configuración de preferencias y géneros musicales | Implementado y funcional | `movil/perfil/02_seleccion_generos_favoritos.png` |
| M-09 | `explorar/index.tsx` | Exploración de catálogo musical móvil (`CatalogScreen`) | Implementado y funcional | `movil/catalogo/01_explorar_catalogo_movil.png` |
| M-10 | `explorar/index.tsx` (buscar)| Búsqueda dinámica de canciones y artistas | Implementado y funcional | `movil/catalogo/02_busqueda_tiempo_real_movil.png` |
| M-11 | `explorar/[id].tsx` | Detalle de pista y opciones de audio | Implementado y funcional | `movil/catalogo/03_detalle_cancion_movil.png` |
| M-12 | `reproduciendo.tsx` (mini) | Mini-reproductor persistente en barra inferior | Implementado y funcional | `movil/reproductor/01_mini_player_barra_movil.png` |
| M-13 | `reproduciendo.tsx` (full) | Reproductor nativo pantalla completa (`NativePlayback`)| Implementado y funcional | `movil/reproductor/02_reproductor_pantalla_completa_movil.png`|
| M-14 | `perfil-artistico.tsx` | Perfil artístico cabecera móvil | Implementado y funcional | `movil/artista/01_perfil_artistico_cabecera.png` |
| M-15 | `perfil-artistico.tsx` (form)| Perfil artístico datos y biografía móvil | Implementado y funcional | `movil/artista/02_perfil_artistico_formulario.png` |
| M-16 | `conciertos/[id].tsx` | Detalle de concierto y compra de tickets móvil | Implementado en código / Prototipo Word | `movil/entradas/01_detalle_concierto_compra_movil.png` |
| M-17 | `mis-entradas.tsx` | Bóveda de tickets con código QR para escaneo | Implementado en código / Prototipo Word | `movil/entradas/02_mis_entradas_qr_movil.png` |
| M-18 | `dj.tsx` | Asistente conversacional DJ AI en móvil | Implementado en código / Prototipo Word | `movil/catalogo/04_asistente_dj_ai_movil.png` |
| M-19 | `validar-qr.tsx` | Escáner y validador de entradas para Verificador | Implementado en código (`VerifierScanScreen`) | Pendiente de captura física con cámara de smartphone |

---

## 3. DIFERENCIAS RELEVANTES ENTRE EL DOCUMENTO WORD Y EL CÓDIGO FUENTE REAL

Durante la contrastación exhaustiva entre el documento oficial `SW1 doc proyecto grupal oficial.docx` y el repositorio real, se identificaron discrepancias arquitectónicas y funcionales que marcan la frontera entre la **planificación teórica académica** y el **desarrollo técnico consolidado**:

### 3.1. Módulos Sociales, Comunidades y Chat (No implementados en código)
- **Definición en Documento Word:** En el Capítulo II (Tabla 27 de Casos de Uso) y en el Capítulo IV (historias HU-10, HU-11, HU-12) se contemplaban:
  - *CU-11: Gestionar red social* (publicaciones, comentarios, reacciones de usuarios).
  - *CU-12 / CU-13: Gestionar relaciones sociales y grupos/comunidades musicales*.
  - *CU-14: Gestionar chat y mensajería en tiempo real mediante WebSockets*.
- **Evidencia en el Código Fuente Real:** 
  - La inspección del directorio `backend/src/` revela que no existen entidades (`entity`), controladores (`controller`), servicios (`service`) ni tablas de migración relacionadas con publicaciones sociales, foros de comunidad ni sockets de mensajería bidireccional.
  - Ni el frontend web (`frontend/src/`) ni el aplicativo móvil (`mobile/src/`) cuentan con vistas, rutas o componentes dedicados a feeds sociales o salas de chat.
- **Tratamiento en el Manual de Usuario:** En los acápites 3.9, 3.10 y 3.11 del Capítulo III, se declara expresamente que dichas funcionalidades pertenecen a la especificación de alcance futuro y no están presentes en la versión operativa v1.0.0, cumpliendo el principio de no engañar al usuario ni inventar funcionalidades ficticias.

### 3.2. Notificaciones Masivas Push
- **Definición en Documento Word:** *CU-19 / HU-23* planteaba notificaciones push automáticas para avisos de conciertos y actividad comunitaria.
- **Evidencia en el Código Fuente Real:** `mobile/package.json` incluye la dependencia `expo-notifications`, pero no existe un servicio de envío de notificaciones push remotas (APNs/FCM) implementado en el backend de NestJS. Solo se manejan alertas locales en la interfaz. Se documenta como funcionalidad en desarrollo técnico.

### 3.3. Numeración y Priorización de Casos de Uso en Sprints Reales
- **En el Documento Word:** Los casos de uso se catalogan teóricamente de CU-01 a CU-21.
- **En la Ejecución Técnica Real (Documentada en `docs/`):** El equipo reestructuró y profundizó el desarrollo de los casos de uso nucleares en 24 unidades técnicas:
  - **CU01 - CU02:** Registro, login, bienvenida y onboarding.
  - **CU03:** Perfil y preferencias musicales (géneros favoritos).
  - **CU04:** Perfil artístico web y móvil.
  - **CU05:** Publicación de canciones (subida de archivos WAV/MP3, portada y metadatos).
  - **CU06:** Organización de lanzamientos (álbumes, singles y EPs).
  - **CU07:** Catálogo musical y buscador dinámico.
  - **CU08:** Streaming de audio continuo y controles de reproducción.
  - **CU09 - CU10:** Playlists personalizadas y sistema de favoritos.
  - **CU11:** Registro automático de historial de escucha.
  - **CU12:** Algoritmo de recomendaciones musicales por similitud y preferencias.
  - **CU13 - CU14:** Asistente conversacional DJ AI integrado con Ollama local y modelo Liquid AI.
  - **CU15 - CU18:** Cartelera de conciertos y pasarela de pago simulada (Sandbox local).
  - **CU17 - CU24:** Cancelación de eventos, reembolsos y estadísticas analíticas de organizador.
  - **CU19 - CU23:** Recomendaciones de conciertos según afinidad musical y estadísticas generales.
  - **CU20 - CU22:** Compra de entradas, emisión de tickets con código QR criptográfico y escáner de verificación para personal de acceso.

---

## 4. LIMITACIONES DE EJECUCIÓN DEL ENTORNO LOCAL Y ESTADO DE SERVICIOS

Durante la sesión de trabajo y generación de evidencia:
1. **Frontend Web (Vite):** Se ejecutó de manera nativa e independiente en el puerto `5173`. Todas las pantallas web fueron capturadas en alta resolución mediante Microsoft Edge headless y Playwright.
2. **Motor de Inteligencia Artificial (Ollama):** Se verificó escuchando activamente en el puerto `11434`, disponiendo del modelo `LiquidAI/lfm2.5-1.2b-instruct:q4_k_m` precargado para las consultas del DJ AI.
3. **Base de Datos PostgreSQL (Docker):** El daemon de Docker Desktop requería elevación y sesión de escritorio interactiva para exponer el contenedor en el puerto `5433`. Los servidores persistentes conservan su estado previo verificado en `docs/servicios-final-state.json`.
4. **Dispositivo Móvil Físico:** Las capturas móviles documentadas corresponden a las sesiones reales registradas con Expo SDK 58 y almacenadas en el directorio de evidencias de desarrollo `tmp/`. La prueba del escáner QR con la cámara física de un smartphone permanece identificada como verificación de campo en hardware real.

---

## 5. REPOSITORIO DE CAPTURAS GENERADAS

Todas las imágenes se encuentran archivadas y organizadas de forma metódica en `documentacion/manual-usuario/capturas/`:
- `general/` (7 archivos: sellos UAGRM, FICCT, carátulas de aprobación, diagramas de arquitectura C4 y códigos QR).
- `web/acceso/` (5 capturas web: landing, login, registro, recuperación y perfil).
- `web/catalogo/` (5 capturas web: dashboard, exploración, búsqueda, modal de pista y reproductor).
- `web/mi-musica/`, `web/dj/`, `web/conciertos/`, `web/tickets/`, `web/estadisticas/` (capturas de cada módulo web).
- `web/artista/` (5 capturas web: perfil artístico, dashboard, publicación de canción, catálogo y lanzamientos).
- `web/organizador/` (captura del panel de gestión de eventos y precios).
- `movil/onboarding/` (3 capturas reales: slides de bienvenida).
- `movil/acceso/` (3 capturas reales: login, registro y recuperación móvil).
- `movil/perfil/` (2 capturas reales: datos y selección de preferencias musicales).
- `movil/catalogo/` (4 capturas: exploración, búsqueda en tiempo real, detalle de canción y asistente DJ).
- `movil/reproductor/` (2 capturas: mini-player en barra y reproductor nativo completo).
- `movil/artista/` (2 capturas: cabecera y formulario artístico).
- `movil/entradas/` (2 capturas: flujo de compra y ticket con código QR).

---

## 6. CONCLUSIÓN DE AUDITORÍA

El Manual de Usuario de Sonic Ledger refleja fielmente el estado operativo de la plataforma, sirviendo como un documento de ingeniería de software riguroso, formal y pedagógico, plenamente alineado con los requerimientos académicos de la materia INF-422.
