import numpy as np
import cv2

# Tuning variables
show_plot = True
show_proc = True
threshold = 130
blur = (5,5)
min_area = 10

def track(video):
    vid = cv2.VideoCapture(video)
    bg = cv2.createBackgroundSubtractorMOG2(history=1000)
    coords = []
    while True:
        ret, frame = vid.read()
        if not ret: #Stop when video ends
            break 
        k = cv2.waitKey(30) & 0xff #Stop with escape key
        if k == 27:
            break

        bg_sub = bg.apply(frame) #background subtraction
        blurred = cv2.blur(bg_sub,blur) #blur
        _, thresh = cv2.threshold(blurred,threshold,255,cv2.THRESH_BINARY) #threshold mask
        contours,_ = cv2.findContours(thresh,cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE) #find contours

        
        try:
            c = max(contours,key=cv2.contourArea)
            M = cv2.moments(c)
            # for c in contours:
            #     if cv2.contourArea(c) > min_area:
            #         # cv2.drawContours(clean,c,-1,(255,255,255),-1)
            #         M.append(cv2.moments(c))

            xy = (M['m10'] / (M['m00'] + 1e-5), M['m01'] / (M['m00'] + 1e-5))
            coords.append(xy)
            # for i in range(len(M)):
            #     xy.append((M[i]['m10'] / (M[i]['m00'] + 1e-5), M[i]['m01'] / (M[i]['m00'] + 1e-5)))

            
            # for i in range(len(xy)):
            #     cv2.circle(clean,(int(xy[i][0]),int(xy[i][1])),100,-1)


            if show_proc:
                clean = np.zeros_like(frame) #make new array
                cv2.circle(clean,(int(xy[0]),int(xy[1])),4,(255,255,255),-1) #plot xy
                cv2.imshow("Real Frame",cv2.resize(frame,(500,500)))
                cv2.imshow("Mask",cv2.resize(clean,(500,500)))
        except:
            None
    vid.release()
    return coords

    # # im = np.zero_like(frame)
    # for xy in coords:
    #     cv2.circle(frame,(int(xy[0]),int(xy[1])),4,(255,255,255),-1)

    # cv2.imshow("Tracked",cv2.resize(frame,(500,500)))
    # # cv2.destroyAllWindows()

    # plt.plot(xy[0,:],xy[1,:])

