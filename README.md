# 🤖 BV Multi-Agent Tugo

Este proyecto es una plataforma de orquestación de agentes inteligentes, con interfaz web (FastAPI) y almacenamiento de interacciones en Azure CosmosDB.

---

## 📁 Estructura del Proyecto

```
bv_ind_multiagent_tugo/
│
├── agents/                         # Agentes inteligentes (Selector, AI Search, Interpreter)
│   ├── rag_agent/
│   │   └── agent_ai_search.py      # Usado para agentes "qual"
│   ├── interpreter_agent/
│   │   └── agent_interpreter.py    # Usado para agentes "quant"
│   ├── selector_agent/
│   │   └── agent_selector.py       # Orquestador, selecciona el agente lógico
│
├── app/
│   └── routes.py                   # Rutas principales de la aplicación FastAPI
│
├── utils/
│   ├── cosmos_utils.py             # Utilidades para CosmosDB
│   ├── blob_utils.py               # Utilidades para Azure Blob Storage
│   └── keyvault.py                 # Utilidades para Azure Key Vault
│
├── static/                         # Archivos estáticos (imágenes, generados, etc.)
│   ├── Tugo3.jpg
│   └── generated/
│
├── templates/                      # Templates Jinja2 para FastAPI
│   ├── chat.html
│   └── login.html
│
├── notebook/                       # Notebooks para pruebas y prototipos
│   └── results_500.csv
│
├── main.py                         # Punto de entrada FastAPI
├── requirements.txt                # Dependencias Python
└── README.md                       # Este archivo
```

---

## 🚀 ¿Qué hace este proyecto?

- Permite a usuarios autenticarse y chatear con agentes inteligentes.
- Orquesta 4 agentes lógicos para responder preguntas o ejecutar tareas especializadas:
  - **agent_pqrs_quant** (cuantitativo)
  - **agent_pqrs_qual** (cualitativo)
  - **agent_survey_quant** (cuantitativo)
  - **agent_survey_qual** (cualitativo)
- El selector (orquestador) decide qué agente base usar según la consulta.
- Guarda todas las interacciones en Azure CosmosDB.
- Interfaz web usando FastAPI y Jinja2.

---

## 🧠 Agentes

La lógica de los 4 agentes se implementa reutilizando dos agentes base:

- **interpreter_agent/agent_interpreter.py**: Usado para agentes "quant" (cuantitativos).
- **rag_agent/agent_ai_search.py**: Usado para agentes "qual" (cualitativos).
- **selector_agent/agent_selector.py**: Orquestador que selecciona el agente lógico adecuado según la consulta.

El selector determina si la consulta debe ser procesada por un agente cuantitativo (interpreter) o cualitativo (ai_search), y selecciona el agente lógico correspondiente.

---

## ☁️ Azure CosmosDB

Las interacciones de usuario se almacenan automáticamente en Azure CosmosDB usando el helper en `utils/cosmos_utils.py`.

---

## ☁️ Azure Blob Storage

Las imágenes generadas por los agentes se almacenan en Azure Blob Storage.
Solo se guarda el nombre del blob en la base de datos; la URL SAS se genera dinámicamente cuando el usuario solicita la imagen.

---

## 🗂️ Organización recomendada

- **app/routes.py**: Todas las rutas de FastAPI.
- **utils/cosmos_utils.py**: Funciones para CosmosDB.
- **utils/blob_utils.py**: Funciones para Azure Blob Storage.
- **agents/**: Lógica de cada agente.
- **templates/**: HTML para la interfaz web.
- **static/**: Archivos estáticos.

---

## ⚙️ Instalación y Ejecución

1. **Clona el repositorio y entra al directorio:**
    ```bash
    git clone <repo-url>
    cd bv_ind_multiagent_tugo
    ```

2. **Crea y configura tu entorno virtual:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # o venv\Scripts\activate en Windows
    pip install -r requirements.txt
    ```

3. **Configura tus variables de entorno (.env):**
    - CosmosDB URL, KEY, DATABASE, CONTAINER
    - Credenciales de Azure para los agentes
    - Claves y nombres para Azure Blob Storage

4. **Ejecuta la aplicación:**
    ```bash
    uvicorn main:app --reload
    ```

5. **Accede a la interfaz web:**
    - Navega a [http://localhost:8000](http://localhost:8000)

---

## 🧑‍💻 Autor

**Manuela Florez**
BigView SAS

---

## 📜 Licencia

Licenciado por **BigView SAS**.
Uso no autorizado prohibido. Contacto: `legal@bigview.ai`

