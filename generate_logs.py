import os
import django
import random
import time
from datetime import datetime

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from logs.models import Server, Log

SERVERS = [
    {'name': 'web-server-01', 'ip_address': '192.168.1.10', 'environment': 'production'},
    {'name': 'api-server-01', 'ip_address': '192.168.1.11', 'environment': 'production'},
    {'name': 'dev-local',     'ip_address': '127.0.0.1',    'environment': 'development'},
]

MESSAGES = {
    'DEBUG':    ['Iniciando conexión a la base de datos', 'Cache limpiado correctamente', 'Configuración cargada'],
    'INFO':     ['Usuario autenticado correctamente', 'Request procesado en 120ms', 'Backup completado'],
    'WARNING':  ['Tiempo de respuesta alto: 800ms', 'Uso de memoria al 75%', 'Reintentando conexión...'],
    'ERROR':    ['No se pudo conectar a la base de datos', 'Token de autenticación inválido', 'Timeout en request'],
    'CRITICAL': ['Servidor sin espacio en disco', 'Base de datos caída', 'Servicio no responde'],
}

SOURCES = ['app.views', 'app.models', 'app.auth', 'app.middleware', 'app.tasks']

LEVELS  = ['DEBUG', 'INFO', 'INFO', 'INFO', 'WARNING', 'WARNING', 'ERROR', 'CRITICAL']

def create_servers():
    for s in SERVERS:
        Server.objects.get_or_create(name=s['name'], defaults=s)
    print(f"✓ {Server.objects.count()} servidores listos")

def generate_logs(cantidad=50):
    servers = list(Server.objects.all())
    created = 0
    for _ in range(cantidad):
        level   = random.choice(LEVELS)
        server  = random.choice(servers)
        message = random.choice(MESSAGES[level])
        source  = random.choice(SOURCES)
        Log.objects.create(
            server=server,
            level=level,
            message=message,
            source=source,
            metadata={'timestamp': datetime.now().isoformat(), 'pid': random.randint(1000, 9999)}
        )
        created += 1

    print(f"✓ {created} logs generados")
    print(f"✓ Total en base de datos: {Log.objects.count()} logs")

if __name__ == '__main__':
    print("Generando datos de prueba...")
    create_servers()
    generate_logs(50)
    print("\n¡Listo! Entrá a http://127.0.0.1:8000/api/logs/ para verlos")