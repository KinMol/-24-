import cv2
import time

cap = cv2.VideoCapture(1)

cv2.namedWindow("k")


def set_brightness(val):
    cap.set(cv2.CAP_PROP_BRIGHTNESS, val / 100)
#定义了一个回调函数，用set函数将当前的val值调整亮度

cv2.createTrackbar("BRI", "k", 50, 100, set_brightness)#创建滑块，并用回调函数调整亮度值

prev_time = time.time()#返回当前时间戳
frame_count = 0#定义变量用于计算当前时间段帧数
fps = 0

#读取第一帧获取参数，用于视频的保存
ret, first_frame = cap.read()
f_h, f_w = first_frame.shape[:2]#?

fourcc = cv2.VideoWriter_fourcc(*'XVID')
out_video = cv2.VideoWriter(r'C:\Users\123\Desktop\shijue.avi', fourcc, 25.0, (f_w, f_h))


while True:
    ret, frame = cap.read()

    h, w = frame.shape[:2]#切片操作，取数组里前两个值赋给h，w

    out_video.write(frame)
    

    frame_count += 1
    current_time = time.time()
    if current_time - prev_time >= 1.0:  #当时间戳的差值为1s时则计算fps
        fps = frame_count / (current_time - prev_time)
        frame_count = 0
        prev_time = current_time
    

    cv2.putText(frame, f"size {w}x{h} | FPS: {fps:.1f} | REC", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)#?

    cv2.imshow("k", frame)


    #按键停止
    key = cv2.waitKey(1) #监听键盘输入
    if key == ord('q'):
          break
    

#释放资源
cap.release()
out_video.release()
cv2.destroyAllWindows()
