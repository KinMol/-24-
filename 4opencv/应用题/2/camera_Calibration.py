import cv2
import numpy as np
import os





def camera_calibration(image_dir, w, h):
    
#     # 创造一个表格用于存放角点的现实世界坐标，每一个角点有xyz三个坐标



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


if __name__ == "__main__":
    # 标定图像文件夹路径（请替换为你的图像路径）
    image_dir = "C:/Users/123/Desktop/shijue/chessboard"
    
    # 棋盘格内角点数量（根据你的棋盘格修改，比如(9,6)表示宽9个，高6个）
    w = 10
    h = 7
    
    # 执行标定
    mtx, dist, rvecs, tvecs = camera_calibration(image_dir, w, h)
    
    # 输出结果
    print(f"内参矩阵:", mtx)
    print(f"畸变系数:", dist)
    print(f"旋转向量:", rvecs) 
    print(f"平移向量:", tvecs)
