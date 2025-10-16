import cv2
import mediapipe as mp
import numpy as np
import matplotlib.pyplot as plt
import math
import pandas as pd
import sys

#-------------------------選擇影片來源-------------------------
import tkinter as tk
from tkinter import filedialog
import os

def select_file():
    # 彈出文件選擇對話框，限制檔案格式為 CSV
    file_path = filedialog.askopenfilename(
        title="選擇 CSV 檔案",
        filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")]
    )
    if file_path:
        file_label.config(text=f"選擇的檔案: {os.path.basename(file_path)}")
        return file_path
    return None

def get_file_path():
    global root, file_label

    # 建立主視窗
    root = tk.Tk()
    root.title("檔案來源選擇")
    
    instruction_label = tk.Label(root, text="請選擇關於影片禎數與步態時期相對應的csv檔")
    instruction_label.pack(pady=20)
    
    # 創建按鈕選擇檔案
    
    select_button = tk.Button(root, text="選擇檔案", command=lambda: select_button_pressed())
    select_button.pack(pady=10)

    # 創建標籤顯示選擇的檔案
    file_label = tk.Label(root, text="未選擇檔案")
    file_label.pack(pady=20)

    # 開始主循環
    root.mainloop()

    # 根據按鈕的選擇返回結果
    return result

def select_button_pressed():
    global result
    result = select_file()
    root.quit()  # 關閉主視窗

# 初始化結果變數
result = None


if len(sys.argv) >1:
        # 安全地訪問 sys.argv[1]
    selected_file_path = sys.argv[1]
else:
    # 使用 get_file_path 函數來獲取選擇的檔案路徑
    selected_file_path = get_file_path()
    # 關閉主視窗，釋放資源
    root.destroy()

# 根據返回的結果進行處理
if selected_file_path:
    print(f"已選擇的檔案路徑: {selected_file_path}")
else:
    print("未選擇任何檔案")



#---------------------------所有步態的階段--------------------------------------------

data_path=selected_file_path

loaded_gait_cycle_df = pd.read_csv(data_path)
frame=loaded_gait_cycle_df['frame']
initial_swing_1=frame.iloc[5]
mid_swing=frame.iloc[6]
terminal_swing=frame.iloc[7]
inintial_contact=frame.iloc[0]
loading_response=frame.iloc[1]
mid_stance=frame.iloc[2]
terminal_stance=frame.iloc[3]
preswing=frame.iloc[4]
initial_swing_2=frame.iloc[8]

#A為起點，B為終點
A=initial_swing_1-5
B=initial_swing_2+5



hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())


mp_drawing = mp.solutions.drawing_utils          # mediapipe 繪圖方法
mp_drawing_styles = mp.solutions.drawing_styles  # mediapipe 繪圖樣式
mp_pose = mp.solutions.pose                      # mediapipe 姿勢偵測
mp_selfie_segmentation = mp.solutions.selfie_segmentation
bg = np.zeros((300, 520, 3), dtype=np.uint8)  # 使用黑色背景

def calculate_angle(b, a, c):
    a=np.array(a)
    b=np.array(b)
    c=np.array(c)
    radians=math.acos(np.clip(np.dot(b-a, c-a) / (np.linalg.norm(b-a) * np.linalg.norm(c-a)), -1.0, 1.0))
    angle = math.degrees(radians)
    return angle

#----------------------------請繼續選擇影片來源(務必為同一人)---------------
import tkinter as tk
from tkinter import filedialog
import os

def select_video():
    file_path = filedialog.askopenfilename(
        title="選擇影片檔案",
        filetypes=[("Video Files", "*.mp4;*.avi"), ("MP4 Files", "*.mp4"), ("AVI Files", "*.avi"), ("All Files", "*.*")]
    )
    if file_path:
        video_label.config(text=f"選擇的影片檔案: {os.path.basename(file_path)}")
        return file_path
    return None

def get_video_path():
    global root, video_label

    # 建立主視窗
    root = tk.Tk()
    root.title("影片來源選擇")

    # 創建按鈕選擇影片
    select_button = tk.Button(root, text="選擇影片", command=lambda: select_button_pressed())
    select_button.pack(pady=10)

    # 創建標籤顯示選擇的影片
    video_label = tk.Label(root, text="未選擇影片")
    video_label.pack(pady=20)

    # 開始主循環
    root.mainloop()

    # 根據按鈕的選擇返回結果
    return result

def select_button_pressed():
    global result
    result = select_video()
    root.quit()  # 關閉主視窗

# 初始化結果變數
result = None

# 使用 get_video_path 函數來獲取選擇的影片路徑

if len(sys.argv) >1:
        # 安全地訪問 sys.argv[1]
    selected_video_path= sys.argv[2]
else:
    # 使用 get_file_path 函數來獲取選擇的檔案路徑
    selected_video_path= get_video_path()
    # 關閉主視窗，釋放資源
    root.destroy()



# 根據返回的結果進行處理
if selected_video_path:
    print(f"已選擇的影片路徑: {selected_video_path}")
else:
    print("未選擇任何影片")


#--------------------------------------
video_path = selected_video_path
# 請替換為你的影片路徑
cap = cv2.VideoCapture(video_path)
#cap = cv2.VideoCapture(0)

# 儲存關節位置的列表
left_hip_x_list = []
left_hip_y_list = []
left_hip_angle_list = []
right_hip_x_list = []
right_hip_y_list = []
right_hip_angle_list = []
left_knee_x_list = []
left_knee_y_list = []
left_knee_angle_list = []
right_knee_x_list = []
right_knee_y_list = []
right_knee_angle_list = []
left_ankle_x_list = []
left_ankle_y_list = []
left_ankle_angle_list = []
right_ankle_x_list = []
right_ankle_y_list = []
right_ankle_angle_list = []
frame_list=[]
total_frame_list=[]
gait_cycle=[]

import tkinter as tk
from tkinter import filedialog
from datetime import datetime
import os


if len(sys.argv) >1:
        # 安全地訪問 sys.argv[1]
    folder_selected = sys.argv[3]
else:
    # 初始化主視窗
    root = tk.Tk()
    root.withdraw()  # 隱藏主視窗

    # 彈出對話框讓用戶選擇儲存資料夾的位置
    folder_selected = filedialog.askdirectory(title="選擇儲存資料夾的位置")


# 檢查用戶是否選擇了資料夾
if folder_selected:
    # 使用當前日期和時間來命名資料夾
    now = datetime.now()
    formatted_date = now.strftime("%Y-%m-%d_%H-%M-%S")
    folder_name = os.path.join(folder_selected, f"SEI_joint_data_{formatted_date}")

    # 檢查資料夾是否存在，若不存在則建立
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
    print(f"資料夾已建立: {folder_name}")
else:
    print("未選擇任何資料夾")


# 啟用姿勢偵測
with mp_pose.Pose(min_detection_confidence=0.5,
        enable_segmentation=True,
        min_tracking_confidence=0.8) as pose, \
     mp_selfie_segmentation.SelfieSegmentation(model_selection=1) as selfie_segmentation:

    if not cap.isOpened():
        print("Cannot open camera")
        exit()
    frame_count=0
    save_frames=[]
    while True:
        try:
            ret, img = cap.read()
            if not ret:
                print("Cannot receive frame")
                break
            
            img = cv2.resize(img, (520, 300))
            img2 = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            results = pose.process(img2)
            try:
                if results.segmentation_mask is not None:
                    condition = np.stack((results.segmentation_mask,) * 3, axis=-1) > 0.1
                    img = np.where(condition, img, bg)
                else:
                    print("Segmentation mask is None")
            except Exception as e:
                print(f"Error in segmentation: {e}")
                pass

        
            total_frame_list.append(frame_count)              
            if A <= frame_count <= B and results.pose_landmarks:
            # 獲取髖關節、膝關節和踝關節的位置信息
                left_hip = results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_HIP]
                right_hip = results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_HIP]
                left_knee = results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_KNEE]
                right_knee = results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_KNEE]
                left_ankle = results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_ANKLE]
                right_ankle = results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_ANKLE]
            
            # 將髖關節、膝關節和踝關節的位置添加到列表中
                left_hip_x_list.append(left_hip.x)
                left_hip_y_list.append(left_hip.y)
                right_hip_x_list.append(right_hip.x)
                right_hip_y_list.append(right_hip.y)
                left_knee_x_list.append(left_knee.x)
                left_knee_y_list.append(left_knee.y)
                right_knee_x_list.append(right_knee.x)
                right_knee_y_list.append(right_knee.y)
                left_ankle_x_list.append(left_ankle.x)
                left_ankle_y_list.append(left_ankle.y)
                right_ankle_x_list.append(right_ankle.x)
                right_ankle_y_list.append(right_ankle.y)
                landmarks = results.pose_landmarks.landmark

                # 繪製髖關節、膝關節和踝關節的位置
                left_shoulder = [landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x, 
                                 landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
                left_hip = [landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x, 
                            landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y]
                left_knee = [landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].x, 
                             landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].y]
                left_ankle = [landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].x, 
                              landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].y]

                left_heel = [landmarks[mp_pose.PoseLandmark.LEFT_HEEL.value].x, 
                             landmarks[mp_pose.PoseLandmark.LEFT_HEEL.value].y]
                left_foot_index = [landmarks[mp_pose.PoseLandmark.LEFT_FOOT_INDEX.value].x, 
                                   landmarks[mp_pose.PoseLandmark.LEFT_FOOT_INDEX.value].y]

                right_shoulder = [landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x, 
                                  landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y]
                right_hip = [landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value].x, 
                             landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value].y]
                right_knee = [landmarks[mp_pose.PoseLandmark.RIGHT_KNEE.value].x, 
                              landmarks[mp_pose.PoseLandmark.RIGHT_KNEE.value].y]
                right_ankle = [landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE.value].x, 
                               landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE.value].y]

                right_heel = [landmarks[mp_pose.PoseLandmark.RIGHT_HEEL.value].x, 
                              landmarks[mp_pose.PoseLandmark.RIGHT_HEEL.value].y]
                right_foot_index = [landmarks[mp_pose.PoseLandmark.RIGHT_FOOT_INDEX.value].x, 
                                    landmarks[mp_pose.PoseLandmark.RIGHT_FOOT_INDEX.value].y]

                left_hip_flexion =  180 - calculate_angle(left_shoulder, left_hip, left_knee)
                right_hip_flexion =  180 - calculate_angle(right_shoulder, right_hip, right_knee)
                left_knee_flexion =  180 - calculate_angle(left_hip, left_knee, left_ankle)
                right_knee_flexion =  180 - calculate_angle(right_hip, right_knee, right_ankle)
                left_knee_ankle_vector = np.array([left_ankle[0] - left_knee[0], left_ankle[1] - left_knee[1]])
                left_heel_foot_index_vector = np.array([left_foot_index[0] - left_heel[0], left_foot_index[1] - left_heel[1]])
                left_ankle_dorsiflexion = np.arccos(np.dot(left_knee_ankle_vector, left_heel_foot_index_vector) / (np.linalg.norm(left_knee_ankle_vector) * np.linalg.norm(left_heel_foot_index_vector))) * 180 / np.pi-90
                
                # 計算右膝、右踝、右腳跟和右腳趾之間的角度
                right_knee_ankle_vector = np.array([right_ankle[0] - right_knee[0], right_ankle[1] - right_knee[1]])
                right_heel_foot_index_vector = np.array([right_foot_index[0] - right_heel[0], right_foot_index[1] - right_heel[1]])
                right_ankle_dorsiflexion = np.arccos(np.dot(right_knee_ankle_vector, right_heel_foot_index_vector) / (np.linalg.norm(right_knee_ankle_vector) * np.linalg.norm(right_heel_foot_index_vector))) * 180 / np.pi-90

                right_ankle_angle_list.append(right_ankle_dorsiflexion)
                left_ankle_angle_list.append(left_ankle_dorsiflexion)
                right_hip_angle_list.append(right_hip_flexion)
                left_hip_angle_list.append(left_hip_flexion)
                right_knee_angle_list.append(right_knee_flexion)
                left_knee_angle_list.append(left_knee_flexion)
                frame_list.append(frame_count)
                img = cv2.resize(img,(640,480))
                black_img = np.zeros_like(img)*255
                drawing_spec = mp_drawing.DrawingSpec(color=(255, 255, 255), thickness=5, circle_radius=2)
                connection_drawing_spec = mp_drawing.DrawingSpec(color=(255, 255, 255), thickness=15)
                #CUSTOM_CONNECTIONS = list(mp_pose.POSE_CONNECTIONS)
                #CUSTOM_CONNECTIONS.extend([(0, 11), (0, 12)])
                
                mp_drawing.draw_landmarks(
                black_img,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS,
                #CUSTOM_CONNECTIONS,
                landmark_drawing_spec=drawing_spec,
                connection_drawing_spec=connection_drawing_spec)
                
                nose = results.pose_landmarks.landmark[0]
                left_shoulder = results.pose_landmarks.landmark[11]
                right_shoulder = results.pose_landmarks.landmark[12]

                nose_coords = (int(nose.x * img.shape[1]), int(nose.y * img.shape[0]))
                left_shoulder_coords = (int(left_shoulder.x * img.shape[1]), int(left_shoulder.y * img.shape[0]))
                right_shoulder_coords = (int(right_shoulder.x * img.shape[1]), int(right_shoulder.y * img.shape[0]))

                #cv2.line(black_img, nose_coords, left_shoulder_coords, (255, 255, 255), 15)
                #cv2.line(black_img, nose_coords, right_shoulder_coords, (255, 255, 255), 15)
                    
                
                
                white_img=black_img

            
                cropped_img = white_img.copy()  # 复制图像以避免修改原始图像
                gray = cv2.cvtColor(cropped_img, cv2.COLOR_BGR2GRAY)    # 轉換成黑白影像
                gray = cv2.medianBlur(gray, 5)  
                pedestrians, weights = hog.detectMultiScale(gray, winStride=(8, 8), padding=(8, 8), scale=1.05)

                            # 检测到行人时，提取每个行人的 ROI 并在图像上绘制矩形框
                for (x, y, w, h) in pedestrians:
                                    # 提取行人的 ROI
                    roi = gray[y:y+h, x:x+w]
                    cv2.rectangle(gray, (x, y), (x+w, y+h), (255, 0, 0), 2)

                if frame_count==terminal_stance:
                    gait_cycle.append(white_img.copy())
                    save_path = os.path.join(folder_name, "terminal_stance.jpg")
                    cv2.imwrite(save_path, white_img.copy())
                if frame_count==initial_swing_1:
                    gait_cycle.append(white_img.copy())
                    save_path = os.path.join(folder_name, "initial_swing_1.jpg")
                    cv2.imwrite(save_path, white_img.copy())
                if frame_count==preswing:
                    gait_cycle.append(white_img.copy())
                    save_path = os.path.join(folder_name, "preswing.jpg")
                    cv2.imwrite(save_path, white_img.copy())
                if frame_count==initial_swing_2:
                    gait_cycle.append(white_img.copy())
                    save_path = os.path.join(folder_name, "initial_swing_2.jpg")
                    cv2.imwrite(save_path, white_img.copy())
                if frame_count==mid_swing:
                    gait_cycle.append(white_img.copy())
                    save_path = os.path.join(folder_name, "mid_swing.jpg")
                    cv2.imwrite(save_path, white_img.copy())
                if frame_count==terminal_swing:
                    gait_cycle.append(white_img.copy())
                    save_path = os.path.join(folder_name, "terminal_swing.jpg")
                    cv2.imwrite(save_path, white_img.copy())
                if frame_count==inintial_contact:
                    gait_cycle.append(white_img.copy())
                    save_path = os.path.join(folder_name, "inintial_contact.jpg")
                    cv2.imwrite(save_path, white_img.copy())

                if frame_count==loading_response:
                    gait_cycle.append(white_img.copy())
                    save_path = os.path.join(folder_name, "loading_response.jpg")
                    cv2.imwrite(save_path, white_img.copy())
                if frame_count==mid_stance:
                    gait_cycle.append(white_img.copy())
                    save_path = os.path.join(folder_name, "mid_stance.jpg")
                    cv2.imwrite(save_path, white_img.copy())
               
                
                cv2.imshow('Cropped Image',gray)
                save_frames.append(white_img.copy())  # 将图像副本添加到列表中
            frame_count += 1
            #img = cv2.resize(img,(640,480))
        
        # 如果按下 'q' 鍵停止並且開始繪製折線圖
            if cv2.waitKey(5) == ord('q'):
                break
        except:
            break

# 關閉攝影機
cap.release()
cv2.destroyAllWindows()



#將8張步態分期圖片，擷取出來，並疊合成一張SEI

import cv2
#import torch
roi_list = []
aligned_rois = []
target_size = (256, 512) 

for idx, frame in enumerate(gait_cycle):
    cv2.imshow(f'Frame {idx}', frame)
    cv2.waitKey(1)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)    # 轉換成黑白影像
    _, binary_roi = cv2.threshold(frame, 0, 255, cv2.THRESH_BINARY)
     
#     binary_roi = np.where(roi > 0, 255, 0).astype(np.uint8)
    moments = cv2.moments(binary_roi)
    if moments["m00"] != 0:
        cX = int(moments["m10"] / moments["m00"])
        cY = int(moments["m01"] / moments["m00"])
    else:
        cX, cY = binary_roi.shape[1] // 2, binary_roi.shape[0] // 2
    
    
    h, w = binary_roi.shape
    center = (h // 2, w // 2)
    shiftX = center[1] - cX
    shiftY = center[0] - cY
    translation_matrix = np.float32([[1, 0, shiftX], [0, 1, shiftY]])
    aligned_roi = cv2.warpAffine(binary_roi, translation_matrix, (w, h))
    roi_list.append(aligned_roi)
    

# Find the maximum shape dimensions
max_height = max([roi.shape[0] for roi in roi_list])
max_width = max([roi.shape[1] for roi in roi_list])

print([roi.shape[0] for roi in roi_list])
print([roi.shape[1] for roi in roi_list])
# Function to pad an array to the target shape
def pad_to_shape(array, target_shape):
    pad_height = target_shape[0] - array.shape[0]
    pad_width = target_shape[1] - array.shape[1]
    padded_array = np.pad(array, ((0, pad_height), (0, pad_width)), mode='constant', constant_values=0)
    return padded_array

# Pad all arrays in roi_list
padded_roi_list = [pad_to_shape(roi, (max_height, max_width)) for roi in roi_list]

# Now compute the mean across the 0-axis

gait_cycle_gei = np.mean(padded_roi_list, axis=0)


cv2.imshow('Gait Energy Image', gait_cycle_gei.astype(np.uint8))
cv2.waitKey(0)
cv2.destroyAllWindows()

    
save_path = os.path.join(folder_name, 'gait_cycle_energy_image.jpg')
cv2.imwrite(save_path, gait_cycle_gei.astype(np.uint8))    



#全部步態週期的SEI
import cv2
#import torch

#  YOLOv5 模型
#model = torch.hub.load('ultralytics/yolov5', 'yolov5s')
roi_list = []
aligned_rois = []
target_size = (256, 512) 

for idx, frame in enumerate(save_frames):
    
    frame_number=A+idx

       
    cv2.imshow(f'Frame {frame_number}', frame)
    

    cv2.waitKey(1)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)    # 轉換成黑白影像
    _, binary_roi = cv2.threshold(frame, 0, 255, cv2.THRESH_BINARY)
     
#     binary_roi = np.where(roi > 0, 255, 0).astype(np.uint8)
    moments = cv2.moments(binary_roi)
    if moments["m00"] != 0:
        cX = int(moments["m10"] / moments["m00"])
        cY = int(moments["m01"] / moments["m00"])
    else:
        cX, cY = binary_roi.shape[1] // 2, binary_roi.shape[0] // 2
    
    
    h, w = binary_roi.shape
    center = (h // 2, w // 2)
    shiftX = center[1] - cX
    shiftY = center[0] - cY
    translation_matrix = np.float32([[1, 0, shiftX], [0, 1, shiftY]])
    aligned_roi = cv2.warpAffine(binary_roi, translation_matrix, (w, h))
    roi_list.append(aligned_roi)
    

    #if not os.path.exists(folder_name):
       # os.makedirs(folder_name)
    #cv2.imwrite(filename, frame)


# Find the maximum shape dimensions
max_height = max([roi.shape[0] for roi in roi_list])
max_width = max([roi.shape[1] for roi in roi_list])

print([roi.shape[0] for roi in roi_list])
print([roi.shape[1] for roi in roi_list])
# Function to pad an array to the target shape
def pad_to_shape(array, target_shape):
    pad_height = target_shape[0] - array.shape[0]
    pad_width = target_shape[1] - array.shape[1]
    padded_array = np.pad(array, ((0, pad_height), (0, pad_width)), mode='constant', constant_values=0)
    return padded_array

# Pad all arrays in roi_list
padded_roi_list = [pad_to_shape(roi, (max_height, max_width)) for roi in roi_list]

# Now compute the mean across the 0-axis

gei = np.mean(padded_roi_list, axis=0)


cv2.imshow('Gait Energy Image', gei.astype(np.uint8))
cv2.waitKey(0)
cv2.destroyAllWindows()
   
save_path = os.path.join(folder_name, 'gait_energy_image.jpg')
cv2.imwrite(save_path, gei.astype(np.uint8))



# 將時間序列作為 x 軸，關節位置作為 y 軸繪製折線圖
#移動平均
time = frame_list

window=3
left_hip_x_df = pd.DataFrame(left_hip_x_list).rolling(window=window).mean()
left_hip_y_df = pd.DataFrame(left_hip_y_list).rolling(window=window).mean()
right_hip_x_df = pd.DataFrame(right_hip_x_list).rolling(window=window).mean()
right_hip_y_df = pd.DataFrame(right_hip_y_list).rolling(window=window).mean()
left_knee_x_df = pd.DataFrame(left_knee_x_list).rolling(window=window).mean()
left_knee_y_df = pd.DataFrame(left_knee_y_list).rolling(window=window).mean()
right_knee_x_df = pd.DataFrame(right_knee_x_list).rolling(window=window).mean()
right_knee_y_df = pd.DataFrame(right_knee_y_list).rolling(window=window).mean()
left_ankle_x_df = pd.DataFrame(left_ankle_x_list).rolling(window=window).mean()
left_ankle_y_df = pd.DataFrame(left_ankle_y_list).rolling(window=window).mean()
right_ankle_x_df = pd.DataFrame(right_ankle_x_list).rolling(window=window).mean()
right_ankle_y_df = pd.DataFrame(right_ankle_y_list).rolling(window=window).mean()
right_ankle_angle_df = pd.DataFrame(right_ankle_angle_list).rolling(window=window).mean()
left_ankle_angle_df = pd.DataFrame(left_ankle_angle_list).rolling(window=window).mean()
right_hip_angle_df = pd.DataFrame(right_hip_angle_list).rolling(window=window).mean()
left_hip_angle_df = pd.DataFrame(left_hip_angle_list).rolling(window=window).mean()
right_knee_angle_df = pd.DataFrame(right_knee_angle_list).rolling(window=window).mean()
left_knee_angle_df = pd.DataFrame(left_knee_angle_list).rolling(window=window).mean()
frame_df = pd.DataFrame(frame_list)


# 繪製左髖關節 x、y 軸位置資訊的折線圖
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(frame_list, left_hip_x_df, label='left_hip_x')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Left Hip Joint X Position Over Time')
plt.legend()

plt.subplot(3, 1, 2)
plt.plot(frame_list, left_hip_y_df, label='left_hip_y')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Left Hip Joint Y Position Over Time')
plt.legend()

plt.subplot(3, 1, 3)
plt.plot(frame_list, left_hip_angle_df, label='left_hip_angle')
plt.xlabel('Time')
plt.ylabel('Angle')
plt.title('Left Hip Joint Angle Over Time')
plt.legend()

plt.tight_layout()


# 繪製右髖關節 x、y 軸位置資訊的折線圖
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(frame_list, right_hip_x_df, label='right_hip_x')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Right Hip Joint X Position Over Time')
plt.legend()

plt.subplot(3, 1, 2)
plt.plot(frame_list, right_hip_y_df, label='right_hip_y')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Right Hip Joint Y Position Over Time')
plt.legend()

plt.subplot(3, 1, 3)
plt.plot(frame_list, right_hip_angle_df, label='right_hip_angle')
plt.xlabel('Time')
plt.ylabel('Angle')
plt.title('Right Hip Joint Angle Over Time')
plt.legend()

plt.tight_layout()


# 繪製左膝關節 x、y 軸位置資訊的折線圖
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(frame_list, left_knee_x_df, label='left_knee_x')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Left Knee Joint X Position Over Time')
plt.legend()

plt.subplot(3, 1, 2)
plt.plot(frame_list, left_knee_y_df, label='left_knee_y')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Left Knee Joint Y Position Over Time')
plt.legend()

plt.subplot(3, 1, 3)
plt.plot(frame_list, left_knee_angle_df, label='left_knee_angle')
plt.xlabel('Time')
plt.ylabel('Angle')
plt.title('Left Knee Joint Angle Over Time')
plt.legend()

plt.tight_layout()

# 繪製右膝關節 x、y 軸位置資訊的折線圖
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(frame_list, right_knee_x_df, label='right_knee_x')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Right Knee Joint X Position Over Time')
plt.legend()

plt.subplot(3, 1, 2)
plt.plot(frame_list, right_knee_y_df, label='right_knee_y')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Right Knee Joint Y Position Over Time')
plt.legend()

plt.subplot(3, 1, 3)
plt.plot(frame_list, right_knee_angle_df, label='right_knee_angle')
plt.xlabel('Time')
plt.ylabel('Angle')
plt.title('Right Knee Joint Angle Over Time')
plt.legend()

plt.tight_layout()

# 繪製左踝關節 x、y 軸位置資訊的折線圖
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(frame_list, left_ankle_x_df, label='left_ankle_x')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Left Ankle Joint X Position Over Time')
plt.legend()

plt.subplot(3, 1, 2)
plt.plot(frame_list, left_ankle_y_df, label='left_ankle_y')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Left Ankle Joint Y Position Over Time')
plt.legend()

plt.subplot(3, 1, 3)
plt.plot(frame_list, left_ankle_angle_df, label='left_ankle_angle')
plt.xlabel('Time')
plt.ylabel('Angle')
plt.title('Left Ankle Joint Angle Over Time')
plt.legend()

plt.tight_layout()

# 繪製右踝關節 x、y 軸位置資訊的折線圖
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(frame_list, right_ankle_x_df, label='right_ankle_x')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Right Ankle Joint X Position Over Time')
plt.legend()

plt.subplot(3, 1, 2)
plt.plot(frame_list, right_ankle_y_df, label='right_ankle_y')
plt.xlabel('Time')
plt.ylabel('Position')
plt.title('Right Ankle Joint Y Position Over Time')
plt.legend()

plt.subplot(3, 1, 3)
plt.plot(frame_list, right_ankle_angle_df, label='right_ankle_angle')
plt.xlabel('Time')
plt.ylabel('Angle')
plt.title('Right Ankle Joint Angle Over Time')
plt.legend()

plt.tight_layout()


import pandas as pd
import os
import sys
import matplotlib.pyplot as plt


# 將數據保存到 CSV 文件中
joint_data = {
    "time": frame_list,
    "left_hip_x": left_hip_x_df,
    "left_hip_y": left_hip_y_df,
    "left_hip_angle": left_hip_angle_df,
    "right_hip_x": right_hip_x_df,
    "right_hip_y": right_hip_y_df,
    "right_hip_angle": right_hip_angle_df,
    "left_knee_x": left_knee_x_df,
    "left_knee_y": left_knee_y_df,
    "left_knee_angle": left_knee_angle_df,
    "right_knee_x": right_knee_x_df,
    "right_knee_y": right_knee_y_df,
    "right_knee_angle": right_knee_angle_df,
    "left_ankle_x": left_ankle_x_df,
    "left_ankle_y": left_ankle_y_df,
    "left_ankle_angle": left_ankle_angle_df,
    "right_ankle_x": right_ankle_x_df,
    "right_ankle_y": right_ankle_y_df,
    "right_ankle_angle": right_ankle_angle_df
}

joint_data_folder = os.path.join(folder_name, 'joint_data')
os.makedirs(joint_data_folder, exist_ok=True)

for joint, data in joint_data.items():
    data = np.array(data).flatten()  # 將數據展平
    df = pd.DataFrame({"time": time, joint: data})
    file_name = os.path.join(joint_data_folder, f"{joint}.csv")
    df.to_csv(file_name, index=False)
# 將所有關節角度列表轉換為DataFrame

all_angle_df = pd.DataFrame({
    "time": time,
    "left_hip_angle": left_hip_angle_df.values.flatten(),
    "right_hip_angle": right_hip_angle_df.values.flatten(),
    "left_knee_angle": left_knee_angle_df.values.flatten(),
    "right_knee_angle": right_knee_angle_df.values.flatten(),
    "left_ankle_angle": left_ankle_angle_df.values.flatten(),
    "right_ankle_angle": right_ankle_angle_df.values.flatten()
})

# 繪製關節角度圖表
def plot_joint_angles(all_angle_df, output_file):
    plt.figure(figsize=(10, 6))
    plt.plot(all_angle_df['time'], all_angle_df['left_hip_angle'])
    plt.plot(all_angle_df['time'], all_angle_df['right_hip_angle'])
    plt.plot(all_angle_df['time'], all_angle_df['left_knee_angle'])
    plt.plot(all_angle_df['time'], all_angle_df['right_knee_angle'])
    plt.plot(all_angle_df['time'], all_angle_df['left_ankle_angle'])
    plt.plot(all_angle_df['time'], all_angle_df['right_ankle_angle'])
    plt.xlabel('Time')
    plt.ylabel('Angle')
    plt.title('Joint Angles')
    plt.legend(['Left Hip', 'Right Hip', 'Left Knee', 'Right Knee', 'Left Ankle', 'Right Ankle'])
    plt.grid(True)
    plt.savefig(output_file)  # 將圖片儲存為JPG檔案
    plt.show()

# 繪製關節角度圖表並存儲為JPG檔案
output_file = os.path.join(folder_name, "all_angle.jpg")
plot_joint_angles(all_angle_df, output_file)

