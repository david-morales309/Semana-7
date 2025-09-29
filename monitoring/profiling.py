# Profiling básico de performance (referencia)
# Puedes usar herramientas como psutil o cProfile para analizar el uso de recursos.

import psutil

def get_cpu_memory_usage():
    process = psutil.Process()
    cpu = process.cpu_percent(interval=1)
    mem = process.memory_info().rss / 1024 / 1024
    return {"cpu_percent": cpu, "memory_mb": mem}
