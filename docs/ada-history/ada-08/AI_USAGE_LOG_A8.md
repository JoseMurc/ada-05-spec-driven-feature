# AI Usage Log — GitHub MCP Integration (ADA-08)

Entradas correspondientes a la herramienta de IA usada en este ADA: **Claude Sonnet 5 / Claude Code**. Ajustar fechas si el trabajo se retomó en días distintos.

## Entry 1

**Tool:** Claude Sonnet 5

**Date:** 04/11/2026

**Stage:** Auditoria Inicial

**Prompt:**

    Haz una auditoria rapida de usando el documento de @ada-05-spec-driven-feature/REPOSITORY_READINESS_AUDIT.md  , donde cada dimension se mide en una escala de 0 a 5, para determinar los puntos por dimension el score de 0-5 se divide entre 5 y se multiplica por el peso de la dimension.

    Lo que se evalua de cada dimension esta en el paso 7 del documento @ADA-08_AgentReady_Repository.pdf :
        1. Entry Point & Navigation - El agente puede descubrir propósito, estructura, archivos relevantes, comandos, 
        tests y fuentes de verdad sin depender de 
        instrucciones manuales.  
        2. Agent Instructions -  AGENTS.md define reglas del proyecto, source of truth, comandos, límites y Definition of Done. 
        3. Build / Run / Test - Comandos reproducibles para instalar, ejecutar, probar y validar. 
        4. Architecture Boundaries - Componentes, responsabilidades y  dependencias están explícitas; el agente sabe dónde NO modificar. 
        5. Requirements & Traceability - Requirements/spec/tasks se conectan por IDs o referencias y evitan duplicación/conflictos. 
        6. Automation & Guardrails - Scripts, lint, hooks o CI convierten reglas importantes en verificaciones automáticas y reutilizables por humanos y agentes. 
        7. Testability & Evidence - Hay pruebas relevantes, criterios verificables y una ruta clara para demostrar que el cambio funciona. 
        8. Safety & Permissions - Secretos, archivos sensibles, operaciones destructivas y acciones externas tienen límites explícitos. 

    La escala de puntuacion tambien se especifica en @ADA-08_AgentReady_Repository.pdf en el paso 8:
    - 0 Ausente. El agente debe inferirlo. 
    - 1 Existe de forma parcial, obsoleta o ambigua. 
    - 2 Útil solo con conocimiento previo del proyecto. 
    - 3 Suficiente para un humano, pero genera fricción para un  agente. 
    - 4 Claro, verificable y normalmente suficiente para trabajo agentic. 
    - 5 Explícito, reproducible, seguro y validado por 
    automatización/evidencia.
    
    Llena el @ada-05-spec-driven-feature/REPOSITORY_READINESS_AUDIT.md  sin demasiados tecnisismos

**AI contribution:** El agente hizo la auditoria inicial preliminar, dando argumentos de las decisiones preliminares y dejando los puntos que se consideraron, asi como los puntos de friccion principales. En el documento se destaco que ya se cubria de buena manera las dimensiones pero quedaban expuestas a desincronizacion de cambios por la falta de automatizacion

**Student decision:** Se acepto la auditorio despues de una revision manual a varios de los puntos, se hicieron cambios a la redaccion y se cambio la puntuacion de Automation & Guardrails de 2/5 a 1/5 debido a que solo existe una configuracion minima de pytest y comandos, ppero no hay lints, integracion continu, hooks ni mucho menos algun tipo de automatizacion.

**Impact:** `REPOSITORY_READINESS_AUDIT_BEFORE.d` creado.

---

## Entry 2

**Tool:** Claude Sonnet 5

**Date:** 04/11/2026

**Stage:** PROMPT DE BEFORE

**Prompt:**



**AI contribution:** 

**Student decision:** 

**Impact:** 

---


## Entry 3

**Tool:** Claude Sonnet 5

**Date:** 04/11/2026

**Stage:** Discoverability / implicit knowledge

**Prompt:**

    No hubo un prompt como tal ya que lo que se añadio a `IMPLICIT_KNOWLEDGE.md` se puso en base a las acciones que tomo el agente en la entrada 2 (ejecucion del before).

**AI contribution:** El agente si bien realizo bien la implementacion y esta funciona, hubo ciertos problemas que resaltaron por sus acciones, por ejemplo:
- No sabe bien donde inicia ya que esta en la carpeta ada-05-spec-driven-feature y el repo esta anidada en otra carpeta del mismo nombre (cosa que se puede solucionar yu se anoto como conocimiento implicito pero igual depende de donde se abra el proyecto).
- Parece tomar como referencia primero `pyproject.toml` y no `README.md` para ejecutar las pruebas, lo que hace que use un comando diferente.
- El agente busca referencias a los FR, AC, SR y VC junto con "domain" y "dominio" en todo el sistema debido a que ningun documento ha documentado el tasks (`TASKS.md` no se actualizo en el prompt de la implementacion por su falta de automatizacion que se habia reportado en la auditoria).

**Student decision:** Se registraron los conocimientos implicitos o "inventados" por el agente junto con el como se describio y como deberia "arreglarse".

**Impact:** `IMPLICIT_KNOWLEDGE.md creado`.

---

## Entry 4

**Tool:** Claude Sonnet 5

**Date:** 04/11/2026

**Stage:** Diseño de AGENTS.md

**Prompt:**

PROMPT USADA PARA EDITAR AGENTS MD

**AI contribution:** 

**Student decision:** 

**Impact:** 

---