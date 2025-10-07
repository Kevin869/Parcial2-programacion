from abc import ABC, abstractmethod
from typing import List

# ========== PATRÓN OBSERVER ==========

class IObservador(ABC):
    """Interfaz para los observadores con método actualizar"""
    
    @abstractmethod
    def actualizar(self, mensaje: str):
        """Método para recibir actualizaciones del sujeto"""
        pass


class Notificacion:
    """Clase que actúa como el sujeto del patrón Observer"""
    
    def __init__(self):
        self._observadores: List[IObservador] = []
    
    def agregarObservador(self, usuario: IObservador):
        """Agregar un observador a la lista"""
        if usuario not in self._observadores:
            self._observadores.append(usuario)
            print(f"✅ {usuario.nombre} suscrito correctamente")
    
    def eliminarObservador(self, usuario: IObservador):
        """Eliminar un observador de la lista"""
        if usuario in self._observadores:
            self._observadores.remove(usuario)
            print(f"❌ {usuario.nombre} desuscrito correctamente")
    
    def notificarObservadores(self, mensaje: str):
        """Notificar a todos los observadores"""
        print(f"\n📢 Enviando notificación a {len(self._observadores)} usuarios: {mensaje}")
        print("-" * 60)
        for observador in self._observadores:
            observador.actualizar(mensaje)

# ========== CLASE USUARIO ==========

class Usuario(IObservador):
    """Clase Usuario que implementa el patrón Observer"""
    
    def __init__(self, nombre: str, email: str, telefono: str):
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
    
    def suscribirse(self, sistema_notificacion):
        """Método para suscribirse a las notificaciones"""
        sistema_notificacion.agregarObservador(self)
    
    def darse_de_baja(self, sistema_notificacion):
        """Método para darse de baja de las notificaciones"""
        sistema_notificacion.eliminarObservador(self)
    
    def actualizar(self, mensaje: str):
        """Método llamado cuando el sujeto notifica un cambio"""
        print(f"👤 {self.nombre} recibió: {mensaje}")
        print(f"   📧 Email: {self.email} | 📞 Tel: {self.telefono}")

# ========== PATRÓN FACTORY METHOD ==========

class INotificacion(ABC):
    """Interfaz para los diferentes tipos de notificación"""
    
    @abstractmethod
    def enviar(self, mensaje: str):
        """Enviar notificación"""
        pass


class EmailNotificacion(INotificacion):
    """Notificación por correo electrónico"""
    
    def enviar(self, mensaje: str):
        print(f"📧 Enviando Email: {mensaje}")
        return True


class SMSNotificacion(INotificacion):
    """Notificación por SMS"""
    
    def enviar(self, mensaje: str):
        print(f"📱 Enviando SMS: {mensaje}")
        return True


class PushNotificacion(INotificacion):
    """Notificación push"""
    
    def enviar(self, mensaje: str):
        print(f"📲 Enviando Push: {mensaje}")
        return True


class NotificacionFactory:
    """Fábrica para crear diferentes tipos de notificaciones"""
    
    def __init__(self):
        self._tipos = {
            "email": EmailNotificacion,
            "sms": SMSNotificacion,
            "push": PushNotificacion
        }

    def crearNotificacion(self, tipo: str) -> INotificacion:
        """Método factory para crear notificaciones según el tipo"""
        clase = self._tipos.get(tipo.lower())
        if not clase:
            raise ValueError(f"Tipo de notificación no soportado: {tipo}")
        return clase()

# ========== SISTEMA DE NOTIFICACIONES ==========

class SistemaNotificaciones:
    """Sistema principal que integra ambos patrones"""
    
    def __init__(self):
        self.notificacion_subject = Notificacion()
        self.notificacion_factory = NotificacionFactory()
    
    def suscribir_usuario(self, usuario: Usuario):
        """Suscribir usuario al sistema de notificaciones"""
        self.notificacion_subject.agregarObservador(usuario)
    
    def desuscribir_usuario(self, usuario: Usuario):
        """Desuscribir usuario del sistema de notificaciones"""
        self.notificacion_subject.eliminarObservador(usuario)
    
    def enviar_notificacion_global(self, mensaje: str):
        """Enviar notificación a todos los usuarios suscritos"""
        self.notificacion_subject.notificarObservadores(mensaje)
    
    def enviar_notificacion_especifica(self, mensaje: str, tipo: str):
        """Enviar notificación específica usando Factory Method"""
        notificacion = self.notificacion_factory.crearNotificacion(tipo)
        print(f"\n🎯 Notificación específica [{tipo.upper()}]:")
        notificacion.enviar(mensaje)

# ========== EJEMPLO DE USO ==========

def main():
    """Función principal para demostrar el sistema"""
    
    print("=== SISTEMA DE NOTIFICACIONES ===")
    print("Implementando Patrón Observer + Factory Method")
    print("=" * 50)
    
    # Crear sistema de notificaciones
    sistema = SistemaNotificaciones()
    
    # Crear usuarios con nombre, email y telefono
    usuario1 = Usuario("Ana García", "ana.garcia@email.com", "+1-234-567-8900")
    usuario2 = Usuario("Carlos López", "carlos.lopez@empresa.com", "+1-987-654-3210")
    usuario3 = Usuario("María Rodríguez", "maria.rodriguez@correo.com", "+1-555-123-4567")
    
    print("\n1. INFORMACIÓN DE USUARIOS CREADOS:")
    print("-" * 35)
    print(f"👤 {usuario1.nombre} | 📧 {usuario1.email} | 📞 {usuario1.telefono}")
    print(f"👤 {usuario2.nombre} | 📧 {usuario2.email} | 📞 {usuario2.telefono}")
    print(f"👤 {usuario3.nombre} | 📧 {usuario3.email} | 📞 {usuario3.telefono}")
    
    print("\n2. SUSCRIPCIÓN DE USUARIOS:")
    print("-" * 30)
    usuario1.suscribirse(sistema.notificacion_subject)
    usuario2.suscribirse(sistema.notificacion_subject)
    usuario3.suscribirse(sistema.notificacion_subject)
    
    print("\n3. NOTIFICACIÓN GLOBAL (Patrón Observer):")
    print("-" * 45)
    sistema.enviar_notificacion_global("Nueva actualización disponible del sistema v2.0")
    
    print("\n4. NOTIFICACIONES ESPECÍFICAS (Patrón Factory Method):")
    print("-" * 55)
    sistema.enviar_notificacion_especifica("Confirmación de registro en el sistema", "email")
    sistema.enviar_notificacion_especifica("Código de verificación: 789012", "sms")
    sistema.enviar_notificacion_especifica("¡Bienvenido al sistema de notificaciones!", "push")
    
    print("\n5. DESUSCRIPCIÓN DE USUARIO:")
    print("-" * 30)
    usuario2.darse_de_baja(sistema.notificacion_subject)
    
    print("\n6. NOTIFICACIÓN DESPUÉS DE DESUSCRIPCIÓN:")
    print("-" * 45)
    sistema.enviar_notificacion_global("Mantenimiento programado para esta noche a las 02:00")
    
    print("\n7. PRUEBA DE TIPO DE NOTIFICACIÓN NO VÁLIDO:")
    print("-" * 50)
    try:
        sistema.enviar_notificacion_especifica("Mensaje de prueba", "whatsapp")
    except ValueError as e:
        print(f"❌ {e}")

if __name__ == "__main__":
    main()
