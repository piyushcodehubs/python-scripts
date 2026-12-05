import psutil

def system_info():
  cpu = psutil.cpu_percent(interval=1)
  ram = psutil.virtual_memory().percent
  disk = psutil.disk_usage('/').percent

  info = {
    "cpu":cpu,
    "ram":ram,
    "disk":disk
  }
  print(info)


system_info()