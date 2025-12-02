
from ultralytics import YOLO
import cv2

# 加载YOLOv12n识别工具
model = YOLO("C:/Users/123/Desktop/shijue/yolo/best.pt")

#  选一张要识别的图片
image_path = "C:/Users/123/Desktop/shijue/yolo/test1.jpg"  


results = model(image_path, conf=0.25)


annotated_image = results[0].plot()

cv2.imshow("1", annotated_image)
cv2.waitKey(0)


