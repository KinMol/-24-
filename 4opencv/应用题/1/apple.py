import cv2
import numpy as np
import math
from PIL import Image, ImageDraw, ImageFont


def color_detection(frame):
    # 定义颜色上下限
    lowred = np.array([160, 120, 100])
    upred = np.array([180, 255, 255])
    lowred2 = np.array([0, 120, 70])
    upred2 = np.array([10, 255, 255])
    upyellow = np.array([25, 255, 100])
    lowyellow = np.array([5, 50, 10])

   

    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # 创建掩码
    red_mask = cv2.inRange(hsv_frame, lowred, upred)
    red2_mask = cv2.inRange(hsv_frame, lowred2, upred2)
    yello_mask = cv2.inRange(hsv_frame, lowyellow, upyellow)

    # 对掩码进行形态学操作
    kernel = np.ones((5, 5), np.uint8)
    red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, kernel)
    red2_mask = cv2.morphologyEx(red2_mask, cv2.MORPH_OPEN, kernel)
    yellow_mask = cv2.morphologyEx(yello_mask, cv2.MORPH_OPEN, kernel)
    combined_mask = red_mask | red2_mask | yellow_mask
    # 找到颜色区域并画方框
    contours, _ = cv2.findContours(combined_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)



    vaild_contours = [c for c in contours if cv2.contourArea(c) > 10]
    if vaild_contours:
        target_contour = max(vaild_contours, key = lambda c:cv2.contourArea(c))
        cv2.drawContours(image, [target_contour], -1, (0,0,255), 2)
        x, y, w, h = cv2.boundingRect(target_contour)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

       

    return frame


# 读取当前目录的test.jpg图片
image = cv2.imread("C:/Users/123/Desktop/shijue/apple/test.jpg")


    # 处理图片
result1 = color_detection(image)

    # 显示结果
cv2.imshow("Color Detection Result", result1)
cv2.waitKey(0)  #按任意键关闭窗口
cv2.destroyAllWindows()