
# 📨 Sistema de Notificaciones (Observer + Factory Method)

Este proyecto implementa un **Sistema de Notificaciones** en Python aplicando los patrones de diseño **Observer** y **Factory Method**, junto con principios **SOLID**.  
Su objetivo es simular un sistema donde varios usuarios pueden **suscribirse** para recibir notificaciones y el sistema puede enviar distintos tipos de mensajes (Email, SMS y Push).

---

## 🧠 Patrones Implementados

### 🔁 Patrón **Observer**
Permite que los objetos (usuarios) se **suscriban** o **deseen de baja** de un sujeto (notificador), de modo que cuando ocurre un evento, todos los observadores reciben una actualización automáticamente.

- **Sujeto:** `Notificacion`  
- **Observadores:** `Usuario`  
- **Interfaz del Observador:** `IObservador`

### 🏭 Patrón **Factory Method**
Permite crear objetos de diferentes tipos de notificación sin especificar sus clases concretas.

- **Interfaz:** `INotificacion`
- **Clases concretas:**  
  - `EmailNotificacion`
  - `SMSNotificacion`
  - `PushNotificacion`
- **Fábrica:** `NotificacionFactory`

---

## 🧩 Principios SOLID Aplicados

| Principio | Descripción | Aplicación |
|------------|--------------|-------------|
| **S** - Single Responsibility | Cada clase tiene una única responsabilidad. | `Usuario`, `Notificacion`, `NotificacionFactory` |
| **O** - Open/Closed | Se pueden agregar nuevos tipos de notificación sin modificar código existente. | Fábrica basada en diccionario |
| **L** - Liskov Substitution | Todas las notificaciones pueden usarse a través de la interfaz `INotificacion`. | Clases concretas de notificación |
| **I** - Interface Segregation | Interfaces pequeñas y específicas. | `IObservador`, `INotificacion` |
| **D** - Dependency Inversion | El sistema depende de abstracciones, no implementaciones. | Uso de interfaces |

---

## ⚙️ Estructura del Proyecto

```
📦 sistema_notificaciones
├── main.py
├── README.md
└── (archivos de clases integrados en un solo script)
```

---
---

## 🧪 Ejemplo de Salida

```
=== SISTEMA DE NOTIFICACIONES ===
Implementando Patrón Observer + Factory Method
==================================================

1. INFORMACIÓN DE USUARIOS CREADOS:
👤 Ana García | 📧 ana.garcia@email.com | 📞 +1-234-567-8900
👤 Carlos López | 📧 carlos.lopez@empresa.com | 📞 +1-987-654-3210
👤 María Rodríguez | 📧 maria.rodriguez@correo.com | 📞 +1-555-123-4567

✅ Ana García suscrito correctamente
✅ Carlos López suscrito correctamente
✅ María Rodríguez suscrito correctamente

📢 Enviando notificación a 3 usuarios: Nueva actualización disponible del sistema v2.0
👤 Ana García recibió: Nueva actualización disponible del sistema v2.0
👤 Carlos López recibió: Nueva actualización disponible del sistema v2.0
👤 María Rodríguez recibió: Nueva actualización disponible del sistema v2.0

🎯 Notificación específica [EMAIL]:
📧 Enviando Email: Confirmación de registro en el sistema
🎯 Notificación específica [SMS]:
📱 Enviando SMS: Código de verificación: 789012
🎯 Notificación específica [PUSH]:
📲 Enviando Push: ¡Bienvenido al sistema de notificaciones!

❌ Carlos López desuscrito correctamente
📢 Enviando notificación a 2 usuarios: Mantenimiento programado para esta noche a las 02:00

❌ Tipo de notificación no soportado: whatsapp
```

---

## 👨‍💻 Clases Principales

| Clase | Descripción |
|--------|--------------|
| `Usuario` | Representa un usuario que recibe notificaciones. |
| `Notificacion` | Gestiona la lista de usuarios suscritos y notifica los mensajes. |
| `SistemaNotificaciones` | Une los patrones y orquesta las operaciones del sistema. |
| `NotificacionFactory` | Crea diferentes tipos de notificación según el parámetro recibido. |
| `EmailNotificacion`, `SMSNotificacion`, `PushNotificacion` | Implementaciones concretas de la interfaz `INotificacion`. |

---

## 💡 Extensiones Posibles

- Agregar nuevas notificaciones (`TelegramNotificacion`, `WhatsAppNotificacion`).
- Guardar logs de notificaciones enviadas.
- Crear interfaz gráfica (GUI) o versión web.
- Integrar con una base de datos real para almacenar usuarios.

---

## 📜 Licencia

Proyecto de práctica educativa.  
Creado con fines de aprendizaje para demostrar el uso de **Patrones de Diseño en Python**.
gt