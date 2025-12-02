import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image as SensorImage
import cv2
from cv_bridge import CvBridge
import numpy as np
import os
from PIL import ImageDraw, ImageFont
import time

image_dir = "/home/kin/chapt3/picture/chessboard"
class SubNode(Node):
    def __init__(self, node):
        super().__init__(node)
        self.subscription = self.create_subscription(SensorImage, 'image_topic', self.image_callback, 10)
        self.bridge = CvBridge()
        self.mtx = None
        self.dist = None
        self.camera_calibration(image_dir)

    def camera_calibration(self,image_dir, pattern_size=(10, 7)):
      
    
    # 创造一个表格用于存放角点的现实世界坐标，每一个角点有xyz三个坐标
      objp = np.zeros((pattern_size[0] * pattern_size[1], 3), np.float32)

#取objp的所有行和前两列，创造两个矩阵，一个放行号一个放列号，通过.T转换为坐标对、
#最后用reshape把xy坐标传回objp中，z为0
      objp[:, :2] = np.mgrid[0:pattern_size[0], 0:pattern_size[1]].T.reshape(-1, 2)  # (x,y,0)





    #收集所有图像的角点坐标
      obj_points = []  # 存照片对应的世界坐标点
      img_points = []  # 存照片对应的图像坐标点
      images = [os.path.join(image_dir, f) for f in os.listdir(image_dir) 
                if f.endswith(('.jpg'))]

      for img_path in images:
          img = cv2.imread(img_path)
          gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
         
        #自动寻找棋盘格的角点的初始坐标
          ret, corners = cv2.findChessboardCorners(gray, pattern_size, None)
        
          if ret:
            # 亚像素级优化角点，更加精确地找到坐标
              criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
              corners2 = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
            #把现实的坐标加入到列表
              obj_points.append(objp)
            #把优化的像素坐标加入列表
              img_points.append(corners2)
            
        

    # 3. 相机标定（核心：调用OpenCV内置函数，实现张友正标定法）
      ret, mtx, dist, rvecs, tvecs = cv2.calibrateCamera(
          obj_points, img_points, gray.shape[::-1], None, None
    )

    

      self.mtx = mtx
      self.dist = dist
    


    def recognize(self,frame):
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


        # combined = np.vstack(target_contour)
          min_rect = cv2.minAreaRect(all_points)
          corners = cv2.boxPoints(min_rect).astype(np.float32)

          cen_x = x + w // 2
          cen_y = y + h // 2
          cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
          cv2.circle(frame, (cen_x, cen_y), 5, (0, 0, 255), -1)



    
    
    
      
      armor_length = 1
      armor_width = 0.5
      armor_points = np.array([[0, 0, 0], [armor_length, 0, 0], [armor_length, armor_width, 0], [0, armor_width, 0]], dtype=np.float32)
      image_point = corners
      dist_coeffs = self.dist
      if corners is not None and len(image_point) == 4:
         success, rvec, tvec = cv2.solvePnP(armor_points, image_point, self.mtx, dist_coeffs)
         if success:
            distance = np.linalg.norm(tvec)
       





      end_time = time.time()
      use_time = (end_time - start_time)*1000
      cv2.putText(frame, f'time:{use_time:.2f}ms', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255 ,0), 2)
      cv2.putText(frame, f'distance:{distance:.2f}m', (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255 ,0), 2)
      cv2.putText(frame, f'center_x:{cen_x:.2f}', (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255 ,0), 2)
      cv2.putText(frame, f'center_y:{cen_y:.2f}', (10, 120), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255 ,0), 2)





      return frame








    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        result = self.recognize(frame)
        
        cv2.imshow('result',result)
        cv2.waitKey(1)




def main():
  
    

    rclpy.init()
    node = SubNode('subnode')
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()