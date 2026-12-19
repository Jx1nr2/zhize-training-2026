# B 计算机视觉  
## OpenCV学习笔记   
1. 基本元素——图片：彩色图是以 B-G-R 通道顺序存储，灰度图只有一个通道  
    - 加载图片  
    ```  
    import cv2
    img = cv2.imread('lena.jpg', 0) //参数1：图片的文件名(在当前文件夹下直接写文件名；否则给出绝对路径)；参数2：读入方式(彩色图：1；灰度图：0；包含透明通道的彩色图：-1)   
    ```  
    - 显示图片:窗口会自适应图片的大小     
    ```
    cv2.imshow('lena', img)//参数 1 是窗口的名字，参数 2 是要显示的图片  
    cv2.waitKey(0)//让程序暂停,参数是等待时间(毫秒 ms),传入 0 的话表示一直等待  
    ```  
    - 也可以用cv2.namedWindow()创建一个窗口，之后再显示图片：  
    `cv2.namedWindow('lena2', cv2.WINDOW_NORMAL)//参数 1 窗口的名字;参数2默认是cv2.WINDOW_AUTOSIZE，表示窗口大小自适应图片，也可以设置为cv2.WINDOW_NORMAL，表示窗口大小可调整`   
    - 保存图片  
    `cv2.imwrite('lena_gray.jpg', img)//参数 1 是包含后缀名的文件名`   
2. 打开摄像头  
    1. 使用cv2.VideoCapture(0)创建 VideoCapture 对象 `capture = cv2.VideoCapture(0) //0是摄像头的编号`  
    2. 用capture.read()截取每一帧图像：`ret, frame = capture.read()//ret是一个布尔值，表示当前这一帧是否获取正确`  
    3. cv2.cvtColor()用来转换颜色 `gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)//这里是将彩色图转为灰度图`  
    4. cap.get(propId)可以获取摄像头的一些属性,propld是从0~18的数字，对应不同属性 `width, height = capture.get(3), capture.get(4)`  
    5. 修改属性值：`cap.set(propId,value)//按照修改之后的分辨率来捕获`  
    6. 播放本地视频 `capture = cv2.VideoCapture('demo_video.mp4')//把摄像头的编号换成本地视频`  
    7. 录制视频：
    ```
    fourcc = cv2.VideoWriter_fourcc(*'MJPG')//规定指定的编码方式  
    outfile = cv2.VideoWriter('output.avi', fourcc, 25., (640, 480)) //输出的文件名、编码方式FourCC码、帧率FPS、要保存的分辨率大小 
    while(capture.isOpened()):
    ret, frame = capture.read()

    if ret:
        outfile.write(frame)  //写入文件
        cv2.imshow('frame', frame)
        if cv2.waitKey(1) == ord('q'):
            break
    else:
        break 
    ```  
3. 图像基本操作  
    - 获取和修改像素点值：获取——通过行列坐标获取某像素点的值，对于彩色图，结果是 B,G,R 三个值的列表，对于灰度图或单通道图，只有一个值，修改也是如此   
    ```
    px = img[100, 90]
    print(px)  # [103 98 197]  
    ```  
    `img[100, 90] = [255, 255, 255]//只是修改，没有保存，原图没更改`  
    - 图片属性：img.shape获取图像的形状，行数（高度）、列数（宽度）和通道数的元组，灰度图只返回行数和列数；img.dtype获取图像数据类型；img.size获取图像总像素数      
    - ROI：感兴趣区域；指定图片范围即可`face = img[100:200, 115:188]`  
    - 通道分割与合并：分割：`b, g, r = cv2.split(img)`;合并：`img = cv2.merge((b, g, r))`  
4. 颜色空间转换：cv2.cvtColor()函数    
    - 视频中特定颜色物体追踪：用HSV代替BGR区分颜色，转换模式为COLOR_BGR2HSV；要想知道某种颜色在 HSV 下的值，可以将它的 BGR 值用cvtColor()转换得到  
5. 阈值分割  
    - 固定阈值分割：像素点值大于阈值变成一类值，小于阈值变成另一类值  
    `ret, th = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY) //参数 1：要处理的原图，一般是灰度图；参数 2：设定的阈值；参数 3：对于THRESH_BINARY、THRESH_BINARY_INV阈值方法所选用的最大阈值，一般为 255；参数 4：阈值的方式，主要有 5 种;ret保存实际阈值；th保存分割后的图像`
    - 自适应阈值：每次取图片的一小部分计算阈值，这样图片不同区域的阈值就不尽相同  
    `th2 = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 4) `  
        - 参数 1：要处理的原图  
        - 参数 2：最大阈值，一般为 255  
        - 参数 3：小区域阈值的计算方式  
            - ADAPTIVE_THRESH_MEAN_C：小区域内取均值  
            - ADAPTIVE_THRESH_GAUSSIAN_C：小区域内加权求和，权重是个高斯核  
        - 参数 4：阈值方法，只能使用THRESH_BINARY、THRESH_BINARY_INV  
        - 参数 5：小区域的面积，如 11 就是 11*11 的小块  
        - 参数 6：最终阈值等于小区域计算出的阈值再减去此值  
    
         
