# 🛡️ AI Customer Support & Guardrail System

Un pipeline de soporte técnico y seguridad de código abierto diseñado para procesar consultas de usuarios con salidas en JSON estructurado (**Llama 3.2**) y auditar respuestas en tiempo real mediante un modelo *LLM-as-a-Judge* (**Granite Guardian 4.1**).

El proyecto funciona **100% de manera local** utilizando **Ollama** e incluye una interfaz gráfica interactiva desarrollada en **Streamlit**.

---

## 📸 Demostración / Screenshots

| Caso Rechazado (Prompt Injection) |
| :---: | :---: |
| ![Consulta Evaluada](assets/Captura1.png) | ![Respuesta Final](assets/Captura2.png) |

---

## 🛠️ Tech Stack

* **Lenguaje:** Python 3.10+
* **Modelos de IA:** Llama 3.2 (3B) & Granite Guardian 4.1
* **Runtime LLM:** Ollama
* **Validación de Datos:** Pydantic
* **Frontend:** Streamlit
* **Sistema Operativo Base:** Linux

---


## 🏗️ Arquitectura del Sistema

El flujo sigue el principio de separación de responsabilidades (SRP) en Python, dividiendo la generación, la auditoría de seguridad y la orquestación:

```text
[Usuario] ──► [Streamlit UI]
                   │
                   ▼
       1. Solicita respuesta estructurada
                   │
                   ▼
     🤖 [Llama 3.2 (3B)] ──► Retorna JSON (Pydantic Schema)
                   │
                   ▼
       2. Audita seguridad y alucinaciones
                   │
                   ▼
     🛡️ [Granite Guardian 4.1] ──► Retorna <score>yes/no</score>
                   │
                   ├──► <score>yes</score> ──► Entrega JSON al cliente
                   └──► <score>no</score>  ──► Bloquea por seguridad
```

---


## 📁 Estructura del Proyecto

```text
proyecto_ia_labs/
├── assets/                  # Capturas de pantalla para la documentación
│   ├── Captura1.png
│   └── Captura2.png
├── models/
│   ├── __init__.py
│   └── schemas.py           # Definición de estructuras con Pydantic
├── services/
│   ├── __init__.py
│   ├── generator.py         # Interacción con Llama 3.2
│   └── auditor.py           # Auditoría con Granite Guardian 4.1
├── .gitignore
├── app.py                   # Interfaz de usuario en Streamlit
├── main.py                  # Orquestador CLI
├── README.md
└── requirements.txt
```

---

## 🚀 Instalación y Ejecución Local

### Prerrequisitos
1. Tener [Ollama](https://ollama.com/) instalado.
2. Descargar los modelos requeridos en la terminal:
   ```bash
   ollama pull llama3.2:latest
   ollama pull granite4.1-guardian:8b 
   ```

### Pasos
1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/mariomoraing/LLM-as-a-Judge.git
   cd TU_REPOSITO
   ```

2. **Crear y activar el entorno virtual:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar la interfaz web:**
   ```bash
   streamlit run app.py
   ```
   Abre tu navegador en `http://localhost:8501`.