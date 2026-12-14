# This tool helps us retrieve the current memory status of our system.

import psutil

def get_ram_usage():

    memory = psutil.virtual_memory()

    return{
        "total_ram_gb": round(memory.total / (1024 ** 3),2),
        "total_usage_memory": round(memory.used / (1024 ** 3), 2),
        "total_available_memory": round(memory.available / (1024 ** 3 ), 2),
        "usage_percentage": memory.percent
    }

