
# A3T K8s Agent

Este proyecto es un agente basado en Flask que utiliza la API de OpenAI para interactuar con un clúster de Kubernetes. Procesa prompts en lenguaje natural para ejecutar comandos de `kubectl`.

## Características

- **Escalar Deployments:** Escala un deployment de Kubernetes hacia arriba o hacia abajo.
- **Obtener Logs de Pods:** Recupera los logs de un pod específico.

## Requisitos

- Python 3.10+
- `kubectl` configurado y con acceso a un clúster de Kubernetes
- Una clave de API de OpenAI

## Instalación

1. **Clona el repositorio:**
   ```bash
   git clone https://github.com/tu-usuario/a3t_k8s.git
   cd a3t_k8s
   ```

2. **Crea y activa un entorno virtual:**
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configura tus variables de entorno:**
   Crea un archivo `.env` en la raíz del proyecto y añade tu clave de API de OpenAI:
   ```
   OPENAI_API_KEY=tu-clave-de-api-aqui
   ```

## Uso

1. **Inicia el servidor Flask:**
   ```bash
   python run.py
   ```
   El servidor se ejecutará en `http://127.0.0.1:5002`.

2. **Interactúa con el agente:**
   Puedes enviar prompts al endpoint `/prompt` usando `curl` o cualquier cliente HTTP.

   **Ejemplo para escalar un deployment:**
   ```bash
   curl -X POST http://127.0.0.1:5002/prompt \
        -H "Content-Type: application/json" \
        -d '{"prompt": "Escala el deployment mi-app a 3 réplicas"}'
   ```

   **Ejemplo para obtener los logs de un pod:**
   ```bash
   curl -X POST http://127.0.0.1:5002/prompt \
        -H "Content-Type: application/json" \
        -d '{"prompt": "Muéstrame los logs del pod mi-app-12345"}'
   ```
