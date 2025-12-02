import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import time
import os


def camera_calibration(image_dir, w, h):
    
    objp = np.array([[x, y, 0] for y in range(h) for x in range(w)], dtype=np.float32)
    





    #收集所有图像的角点坐标
    obj_points = []  # 存照片对应的世界坐标点
    img_points = []  # 存照片对应的图像坐标点


    jpg_file_paths = []


    for file_or_dir_name in os.listdir(image_dir):
        is_jpg_file = file_or_dir_name.endswith(".jpg")


        if is_jpg_file is True:
            full_path = os.path.join(image_dir, file_or_dir_name)
            jpg_file_paths.append(full_path)
   
    for img_path in jpg_file_paths:
        img = cv2.imread(img_path)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        #自动寻找棋盘格的角点的初始坐标
        ret, corners = cv2.findChessboardCorners(gray, (w, h), None)
        
        if ret:
            # 亚像素级优化角点，更加精确地找到坐标
            criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
            corners2 = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
            #把现实的坐标加入到列表
            obj_points.append(objp)
            #把优化的像素坐标加入列表
            img_points.append(corners2)
            
            # 可视化角点
            cv2.drawChessboardCorners(img, (w, h), corners2, ret)
            cv2.imshow('Corners', img)
            cv2.waitKey(200)  # 显示200ms
        

    cv2.destroyAllWindows()

    # 3. 相机标定（核心：调用OpenCV内置函数，实现张友正标定法）
    ret, mtx, dist, rvecs, tvecs = cv2.calibrateCamera(
        obj_points, img_points, gray.shape[::-1], None, None
    )

    

    return mtx, dist ,rvecs, tvecs





def recognize(frame, mtx, dist):
    corners = None
    start_time = time.time()
    distance = 0
    cen_x = 0
    cen_y = 0
    


    gray_image = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    ret, binary_image = cv2.threshold(gray_image, thresh=100, maxval=255, type=cv2.THRESH_BINARY)

    contours,_ =cv2.findContours(binary_image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    target_contour = [c for c in contours if cv2.contourArea(c) > 100]
    if len(target_contour) == 0:
       pass
       
    elif len(target_contour) == 1:
      x, y, w, h = cv2.boundingRect(target_contour[0])
      cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
    
    elif len(target_contour) == 2:
        all_points = np.vstack([contour for contour in target_contour])
        x, y, w, h = cv2.boundingRect(all_points)


        min_rect = cv2.minAreaRect(all_points)#计算能刚好框住所有输入点（all_points）且面积最小的矩形
        corners = cv2.boxPoints(min_rect).astype(np.float32)#将 cv2.minAreaRect 得到的旋转矩形参数（中心、尺寸、角度），转换为矩形 4 个顶点的像素坐标
        #cv2.solvePnP 函数要求输入的图像点（imagePoint）必须是 float32 类型

        cen_x = x + w // 2
        cen_y = y + h // 2
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        cv2.circle(frame, (cen_x, cen_y), 5, (0, 0, 255), -1)



    
    
    

    armor_length = 1
    armor_width = 0.5
    armor_points = np.array([[0, 0, 0], [armor_length, 0, 0], [armor_length, armor_width, 0], [0, armor_width, 0]], dtype=np.float32)
    image_point = corners
    dist_coeffs = dist
    if corners is not None and len(image_point) == 4:
       success, rvec, tvec = cv2.solvePnP(armor_points, image_point, mtx, dist_coeffs)
       if success:
          distance = np.linalg.norm(tvec)
       





    end_time = time.time()
    use_time = (end_time - start_time)*1000
    cv2.putText(frame, f'time:{use_time:.2f}ms', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255 ,0), 2)
    cv2.putText(frame, f'distance:{distance:.2f}m', (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255 ,0), 2)
    cv2.putText(frame, f'center_x:{cen_x:.2f}', (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255 ,0), 2)
    cv2.putText(frame, f'center_y:{cen_y:.2f}', (10, 120), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255 ,0), 2)





    return frame








if __name__ == "__main__":
   cap = cv2.VideoCapture('C:/Users/123/Desktop/shijue/armor_recognize/armor.mp4')
   image_dir = "C:/Users/123/Desktop/shijue/chessboard"
   w = 10
   h = 7
   mtx, dist, rvecs, tvecs = camera_calibration(image_dir, w, h)
   





   while(True):
    ret,frame = cap.read()
    the_image = recognize(frame, mtx, dist)
    cv2.imshow('result', the_image)
    cv2.waitKey(2)




cv2.destroyAllWindows()