import traceback
from training import train_yolov11n

print('DEBUG: starting debug runner')
try:
    train_yolov11n.main()
except Exception:
    print('DEBUG: exception in main:')
    traceback.print_exc()

print('DEBUG: debug runner finished')
