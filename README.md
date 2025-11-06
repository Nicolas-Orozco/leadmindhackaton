# LeadMind AI Project

LeadMind AI es un agente de inteligencia artificial que interactúa con clientes potenciales vía **WhatsApp**, calificando y resumiendo cada conversación. El sistema prioriza los leads según urgencia o interés, permitiendo que el equipo de ventas enfoque sus esfuerzos en los clientes más prometedores.

---

## 🧰 Tecnologías

### Backend
- Lenguaje: Python 3.11  
- Framework: FastAPI  
- Base de datos: PostgreSQL + SQLModel  
- Librerías y servicios: Twilio, OpenAI, pgvector  

### Frontend
- Framework: React + Astro  
- Estilos: TailwindCSS  
- Funcionalidades: CRM de WhatsApp, panel de control para leads calificados, visualización de flujo de conversación entre chatbot y cliente.  

---

## 🚀 Estado actual del proyecto

- ✅ Conversación entre chatbot y usuario funcionando  
- ✅ Panel de control con calificación (scoring) de leads  
- ✅ Resumen de conversación automatizado  
- ✅ Botón para que el equipo de ventas marque la conversación como finalizada  

---

## 📦 Instalación / Setup

Para levantar el proyecto, el usuario necesita:  

- Python 3.11  
- Node.js  
- Astro  
- Docker Compose  

### Pasos

1. Clonar el repositorio:
```bash
git clone https://github.com/tu-usuario/LeadMind-Hackaton.git
cd LeadMind-Hackaton
```

2.Configurar el entorno backend:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
3. Configurar Docker Compose y levantar servicios:
```bash
docker compose up -d
```
4. Generar claves:

Twilio (sandbox de WhatsApp o número real)

OpenAI API Key

5. Inicializar datos:

Generar FAQs personalizados

Publicar productos de la empresa/negocio

6. Probar conversación:

Hacer POST al webhook de Twilio

O enviar mensaje al sandbox de WhatsApp de Twilio para iniciar la conversacion

🧪 Uso básico

Accede al CRM de WhatsApp desde el frontend para ver conversaciones con leads.

Visualiza el panel de control para calificación y resumen de leads.

Marca las conversaciones como finalizadas usando el botón dedicado para ventas.

🗂 Estructura del proyecto
```bash
/app                     # Backend FastAPI
  /modules
    /leads               # Lógica de leads, use cases, repositorios
    /products            # Lógica de productos
/frontend                # Frontend React + Astro
/docker                  # Configuración de contenedores
```
