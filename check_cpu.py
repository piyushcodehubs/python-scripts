import psutil

# print(psutil.cpu_times())
# print(dir(psutil))
# print(psutil.heap_info.__doc__)
# print(psutil.cpu_percent(interval=1))

# for i in range(5):
#   print(psutil.cpu_percent(interval=3))
# else:
#   print("successfully done")




threshold = float(input("Enter the threshold : "))

for i in range(5):
  health = psutil.cpu_percent(interval=1)
  if health > threshold:
    print(health, " Cpu is unhealthy ")
  else:
    print(health,"Healthy")