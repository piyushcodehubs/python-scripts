import psutil
from fastapi import FastAPI

def info():
  cpu = psutil.cpu_percent(interval=1)
  ram = psutil.virtual_memory().percent
  disk = psutil.disk_usage('/').percent

  sys_info={
    "Cpu":cpu,
    "Ram":ram,
    "Disk":disk
  }

  return sys_info


app = FastAPI()

@app.get('/matris')
def matris():
  """
  This matris provide the system informations like
  cpu, ram, disk.
  """
  return info()