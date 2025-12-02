import cv2

start_x, start_y = 0, 0
end_x, end_y = 0, 0
mode = False
current_x, current_y = -1, -1
s_x, s_y = 0, 0


def draw(event, x, y, flags, param):
    global start_x, start_y, end_x, end_y, mode, current_x, current_y, s_x, s_y

    current_x, current_y = x, y#实时更新坐标

    if event == cv2.EVENT_LBUTTONDOWN:
        start_x, start_y = x, y#此时的坐标x，y传给ix，iy
        
        mode = False
    if event == cv2.EVENT_MOUSEMOVE:
        
        mode = True
    #mode可排除单点情况画出的极小矩形
    if event == cv2.EVENT_LBUTTONUP and mode == True:
        end_x, end_y = x, y
        cv2.rectangle(img,(start_x,start_y),(x,y),(255,0,0),3)
        mode = False
        #画完框自动保存
        #计算矩形框出的四个点
        r_x1 = min(start_x, end_x)
        r_y1 = min(start_y, end_y)
        r_x2 = max(start_x, end_x)
        r_y2 = max(start_y, end_y)
        s_x = (start_x + end_x) / 2
        s_y = (start_y + end_y) / 2



    #提取矩形面积
        result_img = img[r_y1:r_y2, r_x1:r_x2]

    #保存提取的区域
        cv2.imwrite('C:/Users/123/Desktop/shijue/mouse/result.jpg', result_img)
    



img = cv2.imread("C:/Users/123/Desktop/shijue/mouse/cat.jpg")


cv2.namedWindow('cat')


cv2.setMouseCallback('cat', draw)#监测鼠标动作,有对应的动作时将event，坐标等信息传输给draw






while(1):
    copy_img = img.copy()#利用副本，每次都会消除原本的矩形，消除拖影
    
    if mode:
        cv2.rectangle(copy_img, (start_x, start_y), (current_x, current_y), (255,0,0), 3)  

    b, g, r = img[current_y, current_x]

    info = f"Co: ({current_x},{current_y}) | color:({r},{g},{b})"

    cv2.putText(copy_img, info, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 1)
    

    cv2.imshow('cat', copy_img)


    
    result = cv2.imread('C:/Users/123/Desktop/shijue/mouse/result.jpg')
    if result is None:
        pass
    elif result is not None:
        cv2.imshow('result', result)
       
    
    






    if s_x != 0 and s_y != 0:
        print("center_co", s_x, s_y)



    key = cv2.waitKey(1)

    if key == ord('q'):
        break
         
        
        
cv2.destroyAllWindows()