import cv2
import numpy as np

# 读取图像
img = cv2.imread("c:/Users/123/Desktop/shijue/canny/image.jpg")
img = cv2.resize(img, (1280, 720)) #调整原始图像大小


hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)#变换色彩空间，



# 定义红色范围
lower_red1 = np.array([0, 100, 100])
upper_red1 = np.array([10, 255, 255])
lower_red2 = np.array([160, 100, 100])
upper_red2 = np.array([180, 255, 255])
mask1 = cv2.inRange(hsv, lower_red1, upper_red1)#二值化
mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
red_mask = mask1 + mask2#红色区域在cv色相环被分割为160-180和0-20，需要两个范围

# 边缘提取
edges = cv2.Canny(red_mask, 50, 150)
edge_img = np.zeros((720, 1280, 3), dtype=np.uint8)
edge_img[edges > 0] = [255, 200, 100]


# 显示结果

result = np.hstack([img, cv2.cvtColor(red_mask, cv2.COLOR_GRAY2BGR), edge_img])
cv2.namedWindow("Result", cv2.WINDOW_NORMAL)
cv2.imshow('Result', result)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 保存边缘图像
cv2.imwrite('edge_result.jpg', edge_img)
