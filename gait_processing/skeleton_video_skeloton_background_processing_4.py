import cv2
import mediapipe as mp
import numpy as np
import matplotlib.pyplot as plt
import math
import pandas as pd
import sys


#-------------選擇影片來源--------------------------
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

def open_camera():
    video_label.config(text="使用攝影機作為影片來源")
    root.quit()  # 關閉主視窗
    return 0

def get_video_path():
    global root, video_label

    # 建立主視窗
    root = tk.Tk()
    root.title("影片來源選擇")

    # 創建按鈕選擇影片
    select_button = tk.Button(root, text="選擇影片", command=lambda: select_button_pressed())
    select_button.pack(pady=10)

    # 創建按鈕開啟攝影機
    camera_button = tk.Button(root, text="開啟攝影機", command=lambda: camera_button_pressed())
    camera_button.pack(pady=10)

    # 創建標籤顯示選擇的影片或攝影機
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

def camera_button_pressed():
    global result
    result = open_camera()
    root.quit()  # 關閉主視窗

# 初始化結果變數
result = None
import sys

# 接收 video_source
if len(sys.argv) > 1:
    selected_video_path  = sys.argv[1]
else:
    print("No video source provided.")

# 使用 get_video_path 函數來獲取選擇的影片路徑或攝影機來源
    selected_video_path = get_video_path()
    root.destroy()
# 根據返回的結果進行處理
if selected_video_path == 0:
    print("使用攝影機作為影片來源")
elif selected_video_path:
    print(f"已選擇的影片路徑: {selected_video_path}")
else:
    print("未選擇任何影片或攝影機")



#---------------------------------
#video_path = r"C:\Users\user\Desktop\高醫醫資\論文\程式\gait_video\暖身運動或收操_20240507122357原始 - 複製.avi"
#video_path=0
#video_path=input()
video_path=selected_video_path
mp_drawing = mp.solutions.drawing_utils          # mediapipe 繪圖方法
mp_drawing_styles = mp.solutions.drawing_styles  # mediapipe 繪圖樣式
mp_pose = mp.solutions.pose# mediapipe 姿勢偵測
mp_selfie_segmentation = mp.solutions.selfie_segmentation
bg = np.zeros((300, 520, 3), dtype=np.uint8)

def calculate_angle(b, a, c):
    a=np.array(a)
    b=np.array(b)
    c=np.array(c)
    radians=math.acos(np.clip(np.dot(b-a, c-a) / (np.linalg.norm(b-a) * np.linalg.norm(c-a)), -1.0, 1.0))
    angle = math.degrees(radians)
    return angle

cap = cv2.VideoCapture(video_path)
car = cv2.CascadeClassifier("haarcascade_fullbody.xml")  

#-----------------------------------------導入影片------------------------------------------

# 储存關節位置的列表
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

global img
# 啟用姿勢偵測

with mp_pose.Pose(min_detection_confidence=0.5,
        enable_segmentation=True,
        min_tracking_confidence=0.8) as pose, \
     mp_selfie_segmentation.SelfieSegmentation(model_selection=1) as selfie_segmentation:

    if not cap.isOpened():
        print("Cannot open camera")
        exit()
    frame_count=0
    while True:
        try:

            ret, img = cap.read()
            if not ret:
                print("Cannot receive frame")
                break
            img = cv2.resize(img, (520, 300))
            img2 = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            results = pose.process(img2)                 # 取得姿勢偵測結果

            try:
                if results.segmentation_mask is not None:
                    condition = np.stack((results.segmentation_mask,) * 3, axis=-1) > 0.1
                    img = np.where(condition, img, bg)
                else:
                    print("Segmentation mask is None")
            except Exception as e:
                print(f"Error in segmentation: {e}")
                pass

            if results.pose_landmarks:
                # 获取髋关节、膝关节和踝关节的位置
                left_hip = results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_HIP]
                right_hip = results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_HIP]
                left_knee = results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_KNEE]
                right_knee = results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_KNEE]
                left_ankle = results.pose_landmarks.landmark[mp_pose.PoseLandmark.LEFT_ANKLE]
                right_ankle = results.pose_landmarks.landmark[mp_pose.PoseLandmark.RIGHT_ANKLE]
            
                # 将髋关节、膝关节和踝关节的位置添加到列表中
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

                # 关节坐标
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
                mp_drawing.draw_landmarks(
                img,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS,
                landmark_drawing_spec=mp_drawing_styles.get_default_pose_landmarks_style())

                cv2.putText(img, str(int(right_ankle_dorsiflexion)) + "deg", 
                    tuple(np.multiply(right_ankle[:2], [640, 480]).astype(int)), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
                cv2.putText(img, str(int(left_ankle_dorsiflexion)) + "deg", 
                tuple(np.multiply(left_ankle[:2], [640, 480]).astype(int)), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
                cv2.putText(img, str(int(left_hip_flexion)) + "deg", 
                tuple(np.multiply(left_hip[:2], [640, 480]).astype(int)), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
                cv2.putText(img, str(int(right_hip_flexion)) + "deg", 
                tuple(np.multiply(right_hip[:2], [640, 480]).astype(int)), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
                cv2.putText(img, str(int(left_knee_flexion)) + "deg", 
                tuple(np.multiply(left_knee[:2], [640, 480]).astype(int)), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
                cv2.putText(img, str(int(right_knee_flexion)) + "deg", 
                tuple(np.multiply(right_knee[:2], [640, 480]).astype(int)), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2, cv2.LINE_AA)
  
            img = cv2.resize(img,(640,480))
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)    # 轉換成黑白影像
            gray = cv2.medianBlur(gray, 5)  
            cars = car.detectMultiScale(gray, 1.5,2 )       # 偵測行人
            for (x, y, w, h) in cars:
                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)   # 繪製外框
            
            frame_count += 1  # 更新幀計數

            # 在幀上顯示幀數
            cv2.putText(img, f"Frame: {frame_count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            cv2.imshow('oxxostudio', img)
        
        # 如果按下 'q' 鍵停止並且開始繪製折線圖
            if cv2.waitKey(5) == ord('q'):
                break
        except:
            break

# 關閉攝影機
cap.release()
cv2.destroyAllWindows()

# 移動平均
time = np.arange(len(frame_list))

window=4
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
#plt.show()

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
#plt.show()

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
#plt.show()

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
#plt.show()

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
#plt.show()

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
#plt.show()


import pandas as pd
import os
import sys
import matplotlib.pyplot as plt
import os
from datetime import datetime
#------------
import tkinter as tk
from tkinter import messagebox

# 創建全域變數 name
name = None

def submit_name():
    global name  # 使用全域變數來保存姓名
    name = name_entry.get()  # 取得輸入的姓名
    if name:
        print(f"取得的姓名是: {name}")  # 在控制台印出姓名
        window.quit()  # 停止主迴圈，但不立即關閉視窗
    else:
        messagebox.showwarning("姓名輸入", "請輸入姓名！")

# 創建主視窗
window = tk.Tk()
window.title("姓名輸入")

# 標籤
name_label = tk.Label(window, text="請輸入姓名:")
name_label.pack()

# 輸入框
name_entry = tk.Entry(window)
name_entry.pack()

# 按鈕
submit_button = tk.Button(window, text="提交", command=submit_name)
submit_button.pack()

# 啟動主迴圈，直到按下提交
window.mainloop()

# 在主迴圈結束後，返回姓名
window.destroy()  # 關閉視窗

print(f"最終取得的姓名是: {name}")

#------------

#------------
import tkinter as tk
from tkinter import filedialog
from datetime import datetime
import os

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
    folder_name_1 = os.path.join(folder_selected, f"joint_data_{formatted_date}_{name}")
    folder_name=folder_name_1
    # 檢查資料夾是否存在，若不存在則建立
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
    print(f"資料夾已建立: {folder_name}")
else:
    print("未選擇任何資料夾")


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
    df = pd.DataFrame({"time": frame_list, joint: data})
    file_name = os.path.join(joint_data_folder, f"{joint}.csv")
    df.to_csv(file_name, index=False)


all_angle_df = pd.DataFrame({
    "time": frame_list,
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


print(f"數據已保存到資料夾: {folder_name}")

#-------------------------分辨步態週期------------------------------------------------
try:
    print("condition_1:依據臨床關節角度變化擷取步態分期(normal_gait)")
    print("-------------------using right side limb-------------------")
    #利用knee找周期(Iswing~Iswing)
    from scipy.signal import argrelextrema
    right_knee_angle_df=pd.DataFrame({"time": frame_list, "right_knee_angle":right_knee_angle_df[0]})
    angle_data = right_knee_angle_df['right_knee_angle'].values

    # Find local maxima indices
    peak_indices = argrelextrema(angle_data, np.greater)[0]
    peaks = angle_data[peak_indices]
    peaks_above_30 = peaks[peaks > 25]
    peak_indices_above_30 = peak_indices[peaks > 25]

    # Select the second and third peaks (assuming enough peaks exist)
    second_peak_index = peak_indices_above_30[1]  # Index of the second peak
    third_peak_index = peak_indices_above_30[2]   # Index of the third peak

    #將索引值轉回對應到的frame數
    second_peak_index = frame_list[second_peak_index]
    third_peak_index = frame_list[third_peak_index]
    #peak_indices_above_30 = frame_list[peak_indices_above_30]

    second_peak_value = peaks_above_30[1]         # Value of the second peak
    third_peak_value = peaks_above_30[2]          # Value of the third peak

    if third_peak_index-second_peak_index<25:
        third_peak_index= frame_list[peak_indices_above_30[3]]
    if third_peak_index-second_peak_index<25:
        third_peak_index= frame_list[peak_indices_above_30[4]]
        
    # Plotting
    plt.figure(figsize=(12, 8))
    plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
    #plt.scatter(peak_indices_above_30, peaks_above_30, color='yellow', marker='^', s=100, label='Peaks > 30')
    plt.scatter([second_peak_index, third_peak_index], [second_peak_value, third_peak_value], color='red', marker='s', s=200, label='2nd and 3rd Peaks')

    for i, peak in zip(peak_indices_above_30, peaks_above_30):
        plt.annotate(f'Peak {peak}', xy=(i, peak), xytext=(i, peak + 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

    plt.annotate(f'2nd Peak {second_peak_value}', xy=(second_peak_index, second_peak_value), xytext=(second_peak_index, second_peak_value + 2),
                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

    plt.annotate(f'3rd Peak {third_peak_value}', xy=(third_peak_index, third_peak_value), xytext=(third_peak_index, third_peak_value + 2),
                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

    plt.title('Right Knee Angle Data with Peaks > 30')
    plt.xlabel('Index')
    plt.ylabel('Angle')
    plt.legend()
    plt.grid(True)
    output_file = os.path.join(folder_name, "knee_angle_seperation.jpg")
    plt.savefig(output_file)
    plt.show()


    print("2nd Peak index:", second_peak_index)
    print("2nd Peak value:", second_peak_value)
    print("3rd Peak index:", third_peak_index)
    print("3rd Peak value:", third_peak_value)


    #利用ankle dorsiflexion 最大找terminal stance
    from scipy.signal import argrelextrema
    right_ankle_angle_df=pd.DataFrame({"time": frame_list, "right_ankle_angle":right_ankle_angle_df[0]})
    angle_data = right_ankle_angle_df['right_ankle_angle'].values

    # Find local maxima indices
    peak_indices = argrelextrema(angle_data, np.greater)[0]
    peaks = angle_data[peak_indices]
    peaks_above_10 = peaks[peaks > 10]
    peak_indices_above_10 = peak_indices[peaks > 10]
    #if second_peak_index<peak_indices_above_10<third_peak_index:
        #print(f"terminal_stance={peak_indices_above_10}")

    # Plotting
    plt.figure(figsize=(12, 8))
    plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
    #plt.scatter(peak_indices_above_30, peaks_above_30, color='yellow', marker='^', s=100, label='Peaks > 30')
    #plt.scatter([second_peak_index, third_peak_index], [second_peak_value, third_peak_value], color='red', marker='s', s=200, label='2nd and 3rd Peaks')
    terminal_stance_frame=[]
    terminal_stance_angle=[]
    for i, peak in zip(peak_indices_above_10, peaks_above_10):
        plt.annotate(f'Peak {peak}', xy=(frame_list[i], peak), xytext=(frame_list[i], peak + 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
        if (second_peak_index < frame_list[i]) and (frame_list[i] < third_peak_index):
            terminal_stance_frame.append(i)
            terminal_stance_angle.append(peak)
    terminal_stance_df=pd.DataFrame({"frame":terminal_stance_frame, "angle":terminal_stance_angle})
    #找離ISw最近的dorsiflex
    max_frame = terminal_stance_df['frame'].max()
    corresponding_angle = terminal_stance_df.loc[terminal_stance_df['frame'] == max_frame, 'angle'].values[0]
    TSt_frame=frame_list[max_frame]
    print(f"TSt: {frame_list[max_frame]}frames,{corresponding_angle}angle ")
    plt.annotate(f"terminal_stance:{corresponding_angle}angle", xy=(frame_list[max_frame], corresponding_angle), xytext=(frame_list[max_frame], corresponding_angle+ 2),
                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
    plt.scatter(frame_list[max_frame], corresponding_angle, color='red', marker='s', s=100, label='terminal_stance')

    terminal_stance_frame=frame_list[max_frame]
    plt.title('Right Ankle Angle Data with Peaks > 10')
    plt.xlabel('Index')
    plt.ylabel('Angle')
    plt.legend()
    plt.grid(True)
    output_file = os.path.join(folder_name, "terminal_stance.jpg")
    plt.savefig(output_file)
    plt.show()

    #利用ankle plantarflexion 最大找preswing
    from scipy.signal import argrelextrema
    # Find local maxima indices
    peak_indices = argrelextrema(angle_data, np.less)[0]
    peaks = angle_data[peak_indices]
    peaks_below_15 = peaks[peaks <-15]
    peak_indices_below_15 = peak_indices[peaks<-15]
    # Plotting
    plt.figure(figsize=(12, 8))
    plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')

    distance_list=[]
    frames_list=[]
    angle_list=[]
    for i, peak in zip(peak_indices_below_15, peaks_below_15):
        plt.annotate(f'Peak {peak}', xy=(frame_list[i], peak), xytext=(frame_list[i], peak + 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
        distance = abs(frame_list[i] - third_peak_index)
        distance_list.append(distance)
        frames_list.append(i)
        angle_list.append(peak)
    #找離ISw最近的plantarflex視為preswing
    preswing_df=pd.DataFrame({"frame":frames_list, "distance":distance_list, "angle":angle_list})
    min_distance = preswing_df['distance'].min()
    corresponding_frame = preswing_df.loc[preswing_df['distance'] == min_distance, 'frame'].values[0]
    corresponding_angle = preswing_df.loc[preswing_df['distance'] == min_distance, 'angle'].values[0]
    print(f"preswing: {frame_list[corresponding_frame]}frames,{corresponding_angle}angle ")
    plt.annotate(f"preswing:{corresponding_angle}angle", xy=(frame_list[max_frame], corresponding_angle), xytext=(frame_list[max_frame], corresponding_angle+ 2),
                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
    plt.scatter(frame_list[corresponding_frame], corresponding_angle, color='red', marker='s', s=100, label='terminal_stance')

    preswing_frame=frame_list[corresponding_frame]

    plt.title('Right Ankle Angle Data with Peaks < -15')
    plt.xlabel('Index')
    plt.ylabel('Angle')
    plt.legend()
    plt.grid(True)
    output_file = os.path.join(folder_name, "preswing.jpg")
    plt.savefig(output_file)
    plt.show()


    #利用knee flexion 25度 找MSw
    from scipy.signal import argrelextrema
    angle_data = right_knee_angle_df['right_knee_angle'].values
    # Plotting
    plt.figure(figsize=(12, 8))

    plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')


    frames_list=[]
    angle_list=[]
    for index, row in right_knee_angle_df.iterrows():
        angle = row['right_knee_angle']
        frame = row['time']
        
        if 20 < angle < 30 and  second_peak_index<frame<third_peak_index:
            frames_list.append(frame)
            angle_list.append(angle)
            
            plt.annotate(
                'MSw', 
                xy=(frame, angle), 
                xytext=(frame, angle + 2),
                arrowprops=dict(facecolor='black', arrowstyle='->'),
                bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white')
            )

    #找MSw
    MSw_df=pd.DataFrame({"frame":frames_list, "angle":angle_list})
    first_angle_value = MSw_df['angle'].values[0]
    corresponding_frame = MSw_df.loc[MSw_df['angle'] == first_angle_value, 'frame'].values[0]
    corresponding_frame = int(corresponding_frame)
    print(f"MSw: {corresponding_frame}frames,{first_angle_value}angle ")
    plt.annotate(f"MSw:{first_angle_value}angle", xy=(corresponding_frame, first_angle_value), xytext=(corresponding_frame, first_angle_value+ 2),
                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
    plt.scatter(corresponding_frame, first_angle_value, color='red', marker='s', s=100, label='Mid_swing')

    mid_swing_frame=corresponding_frame

    plt.title('Right Knee Angle Data within 20~25')
    plt.xlabel('Index')
    plt.ylabel('Angle')
    plt.legend()
    plt.grid(True)
    output_file = os.path.join(folder_name, "mid_swing.jpg")
    plt.savefig(output_file)
    plt.show()



    #利用第一個接近0的最小值找IC，前一張為Terminal_swing
    from scipy.signal import argrelextrema
    angle_data = right_knee_angle_df['right_knee_angle'].values

    # Find local maxima indices
    peak_indices = argrelextrema(angle_data, np.less)[0]
    peaks = angle_data[peak_indices]
    peaks_below_10 = peaks[peaks <10]
    peak_indices_below_10 = peak_indices[peaks <10]

    # Plotting
    plt.figure(figsize=(12, 8))
    plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')

    frames_list=[]
    angle_list=[]

    for i, peak in zip(peak_indices_below_10, peaks_below_10):
        if second_peak_index<frame_list[i]<third_peak_index:
            frames_list.append(i)
            angle_list.append(peak)
            

    #找IC
    IC_df=pd.DataFrame({"frame":frames_list, "angle":angle_list})
    corresponding_frame = IC_df['frame'].iloc[0]  # Get the first frame
    corresponding_angle = IC_df['angle'].iloc[0]  # Get the corresponding angleprint(f"MSw: {corresponding_frame}frames,{Max_angle}angle ")
    plt.annotate(f"IC:{corresponding_angle}angle", xy=(frame_list[corresponding_frame], corresponding_angle), xytext=(frame_list[corresponding_frame], corresponding_angle+ 2),
                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
    plt.scatter(frame_list[corresponding_frame], corresponding_angle, color='red', marker='s', s=100, label='Mid_swing')

     
    plt.annotate(f"TSw:{angle_data[corresponding_frame-1]}angle", xy=(frame_list[corresponding_frame-1], angle_data[corresponding_frame-1]), xytext=(frame_list[corresponding_frame-1], angle_data[corresponding_frame-1]+ 5),
                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
    plt.scatter(frame_list[corresponding_frame-1], angle_data[corresponding_frame-1], color='red', marker='s', s=100, label='TSw')

    IC_frame=frame_list[corresponding_frame]
    Terminal_swing_frame=frame_list[corresponding_frame-1]
    print(f"IC: {IC_frame}frames,{corresponding_angle}angle ")
    print(f"TSw: {Terminal_swing_frame}frames,{angle_data[corresponding_frame-1]}angle ")

    plt.title('Right Knee Angle Data below 10')
    plt.xlabel('Index')
    plt.ylabel('Angle')
    plt.legend()
    plt.grid(True)
    output_file = os.path.join(folder_name, "IC.jpg")
    plt.savefig(output_file)
    plt.show()


    #利用knee angle第一個局部極大值找LR
    from scipy.signal import argrelextrema
    angle_data = right_knee_angle_df['right_knee_angle'].values

    # Find local maxima indices
    peak_indices = argrelextrema(angle_data, np.greater)[0]
    peaks = angle_data[peak_indices]
    peaks_below_20 = peaks[peaks <20]
    peak_indices_below_20 = peak_indices[peaks <20]

    # Plotting
    plt.figure(figsize=(12, 8))
    plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')

    frames_list=[]
    angle_list=[]

    for i, peak in zip(peak_indices_below_20, peaks_below_20):
        if second_peak_index<frame_list[i]<third_peak_index:
            frames_list.append(i)
            angle_list.append(peak)
            

    #找LR
    LR_df=pd.DataFrame({"frame":frames_list, "angle":angle_list})
    corresponding_frame = LR_df['frame'].iloc[-1]  # Get the first frame
    if int(third_peak_index-corresponding_frame)<int((second_peak_index+third_peak_index)/4):
            corresponding_frame = LR_df['frame'].iloc[-2]  # Get the second frame
    #if corresponding_frame<int((second_peak_index+third_peak_index)/3):
            #corresponding_frame = LR_df['frame'].iloc[2]  # Get the third frame  
    corresponding_angle = LR_df['angle'].iloc[-1]  # Get the corresponding angleprint(f"MSw: {corresponding_frame}frames,{Max_angle}angle ")
    if int(third_peak_index-corresponding_frame)<int((second_peak_index+third_peak_index)/4):
        corresponding_angle = LR_df['angle'].iloc[-2]
    plt.annotate(f"LR:{corresponding_angle}angle", xy=(frame_list[corresponding_frame], corresponding_angle), xytext=(frame_list[corresponding_frame], corresponding_angle+ 2),
                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
    plt.scatter(frame_list[corresponding_frame], corresponding_angle, color='red', marker='s', s=100, label='LR')

    LR_frame=frame_list[corresponding_frame]
    print(f"LR: {frame_list[corresponding_frame]}frames,{corresponding_angle}angle ")

    plt.title('Right Knee Angle Data within 10-20')
    plt.xlabel('Index')
    plt.ylabel('Angle')
    plt.legend()
    plt.grid(True)
    output_file = os.path.join(folder_name, "LR.jpg")
    plt.savefig(output_file)
    plt.show()


    #利用第"二"個接近0的最小值找MidStance
    from scipy.signal import argrelextrema
    angle_data = right_knee_angle_df['right_knee_angle'].values

    # Find local maxima indices
    peak_indices = argrelextrema(angle_data, np.less)[0]
    peaks = angle_data[peak_indices]
    peaks_below_10 = peaks[peaks <10]
    peak_indices_below_10 = peak_indices[peaks <10]

    # Plotting
    plt.figure(figsize=(12, 8))
    plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')

    frames_list=[]
    angle_list=[]

    for i, peak in zip(peak_indices_below_10, peaks_below_10):
        if second_peak_index<frame_list[i]<third_peak_index:
            frames_list.append(i)
            angle_list.append(peak)
            

    #找MSt
    MSt_df=pd.DataFrame({"frame":frames_list, "angle":angle_list})
    corresponding_frame = MSt_df['frame'].iloc[1]  # Get the first frame
    corresponding_angle = MSt_df['angle'].iloc[1]  # Get the corresponding angleprint(f"MSw: {corresponding_frame}frames,{Max_angle}angle ")
    plt.annotate(f"MSt:{corresponding_angle}angle", xy=(frame_list[corresponding_frame], corresponding_angle), xytext=(frame_list[corresponding_frame], corresponding_angle+ 2),
                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
    plt.scatter(frame_list[corresponding_frame], corresponding_angle, color='red', marker='s', s=100, label='MSt')

    MSt_frame=frame_list[corresponding_frame]

    print(f"MSt: {MSt_frame}frames,{corresponding_angle}angle ")

    plt.title('Right Knee Angle Data below 10')
    plt.xlabel('Index')
    plt.ylabel('Angle')
    plt.legend()
    plt.grid(True)
    output_file = os.path.join(folder_name, "MSt.jpg")
    plt.savefig(output_file)
    plt.show()


    # 將步態數據保存到 CSV 文件中
    #以下順序照正常步態週期排序，initial swing因為是程式切割步態的截斷點，因此有兩個。
    phase_list=["initial_contact", "loading_response", "mid_stance","terminal_stance",
                "preswing", "initial_swing_1", "mid_swing", "terminal_swing", "initial_swing_2"]
    final_frame_list=[IC_frame,LR_frame,MSt_frame,TSt_frame,preswing_frame,second_peak_index, mid_swing_frame,
                      Terminal_swing_frame, third_peak_index]
    gait_cycle_df=pd.DataFrame({"phase":phase_list, "frame":final_frame_list})

    # 指定文件名和保存路径
    file_name = os.path.join(folder_name, "gait_cycle_frames_relation.csv")
    # 将 DataFrame 保存为 CSV 文件
    gait_cycle_df.to_csv(file_name, index=False)
    import subprocess
    selected_csv=file_name
    video_path
    file_path=folder_name
    subprocess.run(['python', 'gait_segmentation+binary_background_processing+GEI_3_5_withoutROI.py', file_name,video_path,file_path])

    
except:
    #用ISw+TSt作為分隔
    #ISw~TSt切MSw, TSw, IC, LR, MSt 5張
    #TSt~ISw切MSt, PSw 2張
    
    #直接用2張ISw切
    try:
        print("-------------------using left side limb-------------------")
        # 利用左膝找周期(Iswing~Iswing)
        '''
        from scipy.signal import argrelextrema
        left_knee_angle_df = pd.DataFrame({"time": frame_list, "left_knee_angle": left_knee_angle_df[0]})
        angle_data = left_knee_angle_df['left_knee_angle'].values

        # Find local maxima indices
        peak_indices = argrelextrema(angle_data, np.greater)[0]
        peaks = angle_data[peak_indices]
        peaks_above_30 = peaks[peaks > 25]
        peak_indices_above_30 = peak_indices[peaks > 25]

        # Select the second and third peaks (assuming enough peaks exist)
        second_peak_index = peak_indices_above_30[1]  # Index of the second peak
        third_peak_index = peak_indices_above_30[2]   # Index of the third peak

        # 將索引值轉回對應到的frame數
        second_peak_index = frame_list[second_peak_index]
        third_peak_index = frame_list[third_peak_index]

        second_peak_value = peaks_above_30[1]         # Value of the second peak
        third_peak_value = peaks_above_30[2]          # Value of the third peak

        if third_peak_index - second_peak_index < 25:
            third_peak_index = frame_list[peak_indices_above_30[3]]
        if third_peak_index - second_peak_index < 25:
            third_peak_index = frame_list[peak_indices_above_30[4]]

        # Plotting
        plt.figure(figsize=(12, 8))
        plt.plot(frame_list, angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
        plt.scatter([second_peak_index, third_peak_index], [second_peak_value, third_peak_value], color='red', marker='s', s=200, label='2nd and 3rd Peaks')

        for i, peak in zip(peak_indices_above_30, peaks_above_30):
            plt.annotate(f'Peak {peak}', xy=(i, peak), xytext=(i, peak + 2),
                         arrowprops=dict(facecolor='black', arrowstyle='->'),
                         bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

        plt.annotate(f'2nd Peak {second_peak_value}', xy=(second_peak_index, second_peak_value), xytext=(second_peak_index, second_peak_value + 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

        plt.annotate(f'3rd Peak {third_peak_value}', xy=(third_peak_index, third_peak_value), xytext=(third_peak_index, third_peak_value + 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

        plt.title('Left Knee Angle Data with Peaks > 30')
        plt.xlabel('Index')
        plt.ylabel('Angle')
        plt.legend()
        plt.grid(True)
        output_file = os.path.join(folder_name, "knee_angle_separation.jpg")
        plt.savefig(output_file)
        plt.show()

        print("2nd Peak index:", second_peak_index)
        print("2nd Peak value:", second_peak_value)
        print("3rd Peak index:", third_peak_index)
        print("3rd Peak value:", third_peak_value)'''
        
        from scipy.signal import argrelextrema
        left_knee_angle_df = pd.DataFrame({"time": frame_list, "left_knee_angle": left_knee_angle_df[0]})
        angle_data = left_knee_angle_df['left_knee_angle'].values

        # Find local maxima indices
        peak_indices = argrelextrema(angle_data, np.greater)[0]
        peaks = angle_data[peak_indices]
        peaks_above_30 = peaks[peaks > 25]
        peak_indices_above_30 = peak_indices[peaks > 25]

        # Select the second and third peaks (assuming enough peaks exist)
        second_peak_index = peak_indices_above_30[1]  # Index of the second peak
        third_peak_index = peak_indices_above_30[2]   # Index of the third peak

        # 將索引值轉回對應到的frame數
        second_peak_index = frame_list[second_peak_index]
        third_peak_index = frame_list[third_peak_index]

        second_peak_value = peaks_above_30[1]         # Value of the second peak
        third_peak_value = peaks_above_30[2]          # Value of the third peak

        if third_peak_index - second_peak_index < 25:
            third_peak_index = frame_list[peak_indices_above_30[3]]
        if third_peak_index - second_peak_index < 25:
            third_peak_index = frame_list[peak_indices_above_30[4]]

        # Plotting
        plt.figure(figsize=(12, 8))
        plt.plot(frame_list, angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
        plt.scatter([second_peak_index, third_peak_index], [second_peak_value, third_peak_value], color='red', marker='s', s=200, label='2nd and 3rd Peaks')

        for i, peak in zip(peak_indices_above_30, peaks_above_30):
            plt.annotate(f'Peak {peak}', xy=(i, peak), xytext=(i, peak + 2),
                         arrowprops=dict(facecolor='black', arrowstyle='->'),
                         bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

        plt.annotate(f'2nd Peak {second_peak_value}', xy=(second_peak_index, second_peak_value), xytext=(second_peak_index, second_peak_value + 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

        plt.annotate(f'3rd Peak {third_peak_value}', xy=(third_peak_index, third_peak_value), xytext=(third_peak_index, third_peak_value + 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

        plt.title('Left Knee Angle Data with Peaks > 30')
        plt.xlabel('Index')
        plt.ylabel('Angle')
        plt.legend()
        plt.grid(True)
        output_file = os.path.join(folder_name, "knee_angle_separation.jpg")
        plt.savefig(output_file)
        plt.show()

        print("2nd Peak index:", second_peak_index)
        print("2nd Peak value:", second_peak_value)
        print("3rd Peak index:", third_peak_index)
        print("3rd Peak value:", third_peak_value)

        # 利用左踝 dorsiflexion 最大找terminal stance
        left_ankle_angle_df = pd.DataFrame({"time": frame_list, "left_ankle_angle": left_ankle_angle_df[0]})
        angle_data = left_ankle_angle_df['left_ankle_angle'].values

        # Find local maxima indices
        peak_indices = argrelextrema(angle_data, np.greater)[0]
        peaks = angle_data[peak_indices]
        peaks_above_10 = peaks[peaks > 10]
        peak_indices_above_10 = peak_indices[peaks > 10]

        # Plotting
        plt.figure(figsize=(12, 8))
        plt.plot(frame_list, angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
        terminal_stance_frame = []
        terminal_stance_angle = []
        for i, peak in zip(peak_indices_above_10, peaks_above_10):
            plt.annotate(f'Peak {peak}', xy=(frame_list[i], peak), xytext=(frame_list[i], peak + 2),
                         arrowprops=dict(facecolor='black', arrowstyle='->'),
                         bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
            if (second_peak_index < frame_list[i]) and (frame_list[i] < third_peak_index):
                terminal_stance_frame.append(i)
                terminal_stance_angle.append(peak)
        terminal_stance_df = pd.DataFrame({"frame": terminal_stance_frame, "angle": terminal_stance_angle})

        # 找離ISw最近的dorsiflex
        max_frame = terminal_stance_df['frame'].max()
        corresponding_angle = terminal_stance_df.loc[terminal_stance_df['frame'] == max_frame, 'angle'].values[0]
        TSt_frame = frame_list[max_frame]
        print(f"TSt: {frame_list[max_frame]}frames, {corresponding_angle}angle ")
        plt.annotate(f"terminal_stance: {corresponding_angle}angle", xy=(frame_list[max_frame], corresponding_angle), xytext=(frame_list[max_frame], corresponding_angle + 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
        plt.scatter(frame_list[max_frame], corresponding_angle, color='red', marker='s', s=100, label='terminal_stance')

        terminal_stance_frame = frame_list[max_frame]
        plt.title('Left Ankle Angle Data with Peaks > 10')
        plt.xlabel('Index')
        plt.ylabel('Angle')
        plt.legend()
        plt.grid(True)
        output_file = os.path.join(folder_name, "terminal_stance.jpg")
        plt.savefig(output_file)
        plt.show()

        # 利用左踝 plantarflexion 最大找preswing
        # Find local minima indices
        peak_indices = argrelextrema(angle_data, np.less)[0]
        peaks = angle_data[peak_indices]
        peaks_below_15 = peaks[peaks < -15]
        peak_indices_below_15 = peak_indices[peaks < -15]

        # Plotting
        plt.figure(figsize=(12, 8))
        plt.plot(frame_list, angle_data, label='Angle Data', marker='o', linestyle='-', color='b')

        distance_list = []
        frames_list = []
        angle_list = []
        for i, peak in zip(peak_indices_below_15, peaks_below_15):
            plt.annotate(f'Peak {peak}', xy=(frame_list[i], peak), xytext=(frame_list[i], peak + 2),
                         arrowprops=dict(facecolor='black', arrowstyle='->'),
                         bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
            distance = abs(frame_list[i] - third_peak_index)
            distance_list.append(distance)
            frames_list.append(i)
            angle_list.append(peak)
        # 找離ISw最近的plantarflex視為preswing
        preswing_df = pd.DataFrame({"frame": frames_list, "distance": distance_list, "angle": angle_list})
        min_distance = preswing_df['distance'].min()
        corresponding_frame = preswing_df.loc[preswing_df['distance'] == min_distance, 'frame'].values[0]
        corresponding_angle = preswing_df.loc[preswing_df['distance'] == min_distance, 'angle'].values[0]
        print(f"preswing: {frame_list[corresponding_frame]}frames, {corresponding_angle}angle ")
        plt.annotate(f"preswing: {corresponding_angle}angle", xy=(frame_list[max_frame], corresponding_angle), xytext=(frame_list[max_frame], corresponding_angle + 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
        plt.scatter(frame_list[corresponding_frame], corresponding_angle, color='red', marker='s', s=100, label='preswing')

        preswing_frame = frame_list[corresponding_frame]

        plt.title('Left Ankle Angle Data with Peaks < -15')
        plt.xlabel('Index')
        plt.ylabel('Angle')
        plt.legend()
        plt.grid(True)
        output_file = os.path.join(folder_name, "preswing.jpg")
        plt.savefig(output_file)
        plt.show()

        # 利用左膝 flexion 25度 找MSw
        angle_data = left_knee_angle_df['left_knee_angle'].values
        # Plotting
        plt.figure(figsize=(12, 8))

        plt.plot(frame_list, angle_data, label='Angle Data', marker='o', linestyle='-', color='b')

        frames_list = []
        angle_list = []
        for index, row in left_knee_angle_df.iterrows():
            angle = row['left_knee_angle']
            frame = row['time']

            if 20 < angle < 30 and second_peak_index < frame < third_peak_index:
                frames_list.append(frame)
                angle_list.append(angle)

        # 找離ISw最近的25度視為MSw
        msw_df = pd.DataFrame({"frame": frames_list, "angle": angle_list})
        min_distance_to_isw = abs(msw_df['frame'] - second_peak_index).min()
        msw_frame = msw_df.loc[abs(msw_df['frame'] - second_peak_index) == min_distance_to_isw, 'frame'].values[0]
        msw_angle = msw_df.loc[abs(msw_df['frame'] - second_peak_index) == min_distance_to_isw, 'angle'].values[0]

        print(f"MSw: {msw_frame} frames, {msw_angle} angle")
        plt.annotate(f"MSw: {msw_angle} angle", xy=(msw_frame, msw_angle), xytext=(msw_frame, msw_angle + 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
        plt.scatter(msw_frame, msw_angle, color='red', marker='s', s=100, label='MSw')

        plt.title('Left Knee Angle Data with Flexion 20-30 Degrees')
        plt.xlabel('Index')
        plt.ylabel('Angle')
        plt.legend()
        plt.grid(True)
        output_file = os.path.join(folder_name, "msw.jpg")
        plt.savefig(output_file)
        plt.show()
            
        #利用第一個接近0的最小值找IC，前一張為Terminal_swing
        from scipy.signal import argrelextrema
        angle_data = left_knee_angle_df['left_knee_angle'].values

        # Find local maxima indices
        peak_indices = argrelextrema(angle_data, np.less)[0]
        peaks = angle_data[peak_indices]
        peaks_below_10 = peaks[peaks <10]
        peak_indices_below_10 = peak_indices[peaks <10]

        # Plotting
        plt.figure(figsize=(12, 8))
        plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')

        frames_list=[]
        angle_list=[]

        for i, peak in zip(peak_indices_below_10, peaks_below_10):
            if second_peak_index<frame_list[i]<third_peak_index:
                frames_list.append(i)
                angle_list.append(peak)
                

        #找IC
        IC_df=pd.DataFrame({"frame":frames_list, "angle":angle_list})
        corresponding_frame = IC_df['frame'].iloc[0]  # Get the first frame
        corresponding_angle = IC_df['angle'].iloc[0]  # Get the corresponding angleprint(f"MSw: {corresponding_frame}frames,{Max_angle}angle ")
        plt.annotate(f"IC:{corresponding_angle}angle", xy=(frame_list[corresponding_frame], corresponding_angle), xytext=(frame_list[corresponding_frame], corresponding_angle+ 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
        plt.scatter(frame_list[corresponding_frame], corresponding_angle, color='red', marker='s', s=100, label='Mid_swing')

         
        plt.annotate(f"TSw:{angle_data[corresponding_frame-1]}angle", xy=(frame_list[corresponding_frame-1], angle_data[corresponding_frame-1]), xytext=(frame_list[corresponding_frame-1], angle_data[corresponding_frame-1]+ 5),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
        plt.scatter(frame_list[corresponding_frame-1], angle_data[corresponding_frame-1], color='red', marker='s', s=100, label='TSw')

        IC_frame=frame_list[corresponding_frame]
        Terminal_swing_frame=frame_list[corresponding_frame-1]
        print(f"IC: {IC_frame}frames,{corresponding_angle}angle ")
        print(f"TSw: {Terminal_swing_frame}frames,{angle_data[corresponding_frame-1]}angle ")

        plt.title('left Knee Angle Data below 10')
        plt.xlabel('Index')
        plt.ylabel('Angle')
        plt.legend()
        plt.grid(True)
        output_file = os.path.join(folder_name, "IC.jpg")
        plt.savefig(output_file)
        plt.show()


        #利用knee angle第一個局部極大值找LR
        from scipy.signal import argrelextrema
        angle_data = left_knee_angle_df['left_knee_angle'].values

        # Find local maxima indices
        peak_indices = argrelextrema(angle_data, np.greater)[0]
        peaks = angle_data[peak_indices]
        peaks_below_20 = peaks[peaks <20]
        peak_indices_below_20 = peak_indices[peaks <20]

        # Plotting
        plt.figure(figsize=(12, 8))
        plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')

        frames_list=[]
        angle_list=[]

        for i, peak in zip(peak_indices_below_20, peaks_below_20):
            if second_peak_index<frame_list[i]<third_peak_index:
                frames_list.append(i)
                angle_list.append(peak)
                

        #找LR
        LR_df=pd.DataFrame({"frame":frames_list, "angle":angle_list})
        corresponding_frame = LR_df['frame'].iloc[-1]  # Get the first frame
        if int(third_peak_index-corresponding_frame)<int((second_peak_index+third_peak_index)/4):
                corresponding_frame = LR_df['frame'].iloc[-2]  # Get the second frame
        #if corresponding_frame<int((second_peak_index+third_peak_index)/3):
                #corresponding_frame = LR_df['frame'].iloc[2]  # Get the third frame  
        corresponding_angle = LR_df['angle'].iloc[-1]  # Get the corresponding angleprint(f"MSw: {corresponding_frame}frames,{Max_angle}angle ")
        if int(third_peak_index-corresponding_frame)<int((second_peak_index+third_peak_index)/4):
            corresponding_angle = LR_df['angle'].iloc[-2]
        plt.annotate(f"LR:{corresponding_angle}angle", xy=(frame_list[corresponding_frame], corresponding_angle), xytext=(frame_list[corresponding_frame], corresponding_angle+ 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
        plt.scatter(frame_list[corresponding_frame], corresponding_angle, color='red', marker='s', s=100, label='LR')

        LR_frame=frame_list[corresponding_frame]
        print(f"LR: {frame_list[corresponding_frame]}frames,{corresponding_angle}angle ")

        plt.title('left Knee Angle Data within 10-20')
        plt.xlabel('Index')
        plt.ylabel('Angle')
        plt.legend()
        plt.grid(True)
        output_file = os.path.join(folder_name, "LR.jpg")
        plt.savefig(output_file)
        plt.show()

        
        #利用第"二"個接近0的最小值找MidStance
        from scipy.signal import argrelextrema
        angle_data = right_knee_angle_df['right_knee_angle'].values


        # Find local maxima indices
        peak_indices = argrelextrema(angle_data, np.less)[0]
        peaks = angle_data[peak_indices]
        peaks_below_10 = peaks[peaks <10]
        peak_indices_below_10 = peak_indices[peaks <10]

        # Plotting
        plt.figure(figsize=(12, 8))
        plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')

        frames_list=[]
        angle_list=[]

        for i, peak in zip(peak_indices_below_10, peaks_below_10):
            if second_peak_index<frame_list[i]<third_peak_index:
                frames_list.append(i)
                angle_list.append(peak)
                

        #找MSt
        MSt_df=pd.DataFrame({"frame":frames_list, "angle":angle_list})
        corresponding_frame = MSt_df['frame'].iloc[1]  # Get the first frame
        corresponding_angle = MSt_df['angle'].iloc[1]  # Get the corresponding angleprint(f"MSw: {corresponding_frame}frames,{Max_angle}angle ")
        plt.annotate(f"MSt:{corresponding_angle}angle", xy=(frame_list[corresponding_frame], corresponding_angle), xytext=(frame_list[corresponding_frame], corresponding_angle+ 2),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
        plt.scatter(frame_list[corresponding_frame], corresponding_angle, color='red', marker='s', s=100, label='MSt')

        MSt_frame=frame_list[corresponding_frame]

        print(f"MSt: {MSt_frame}frames,{corresponding_angle}angle ")

        plt.title('Right Knee Angle Data below 10')
        plt.xlabel('Index')
        plt.ylabel('Angle')
        plt.legend()
        plt.grid(True)
        output_file = os.path.join(folder_name, "MSt.jpg")
        plt.savefig(output_file)
        plt.show()



        # 總結並打印所有周期中的各個階段的框架數和對應角度
        print(f"2nd Peak: {second_peak_index} frames, {second_peak_value} angle")
        print(f"3rd Peak: {third_peak_index} frames, {third_peak_value} angle")
        print(f"Terminal Stance: {terminal_stance_frame} frames, {corresponding_angle} angle")
        print(f"Preswing: {preswing_frame} frames, {corresponding_angle} angle")
        print(f"MSw: {msw_frame} frames, {msw_angle} angle")
        print(f"IC: {IC_frame}frames,{corresponding_angle}angle ")
        print(f"TSw: {Terminal_swing_frame}frames,{angle_data[corresponding_frame-1]}angle ")
        print(f"LR: {frame_list[corresponding_frame]}frames,{corresponding_angle}angle ")
        print(f"MSt: {MSt_frame}frames,{corresponding_angle}angle ")


        # 將所有關鍵事件的數據保存到一個字典中
        # 將所有關鍵事件的數據保存到一個字典中
        gait_cycle_events = {
            "IC": {"frame": IC_frame, "angle": corresponding_angle},
            "LR": {"frame": frame_list[corresponding_frame], "angle": corresponding_angle},
            "MSt": {"frame": MSt_frame, "angle": corresponding_angle},
            "Terminal Stance": {"frame": terminal_stance_frame, "angle": corresponding_angle},
            "Preswing": {"frame": preswing_frame, "angle": corresponding_angle},
            "2nd Peak": {"frame": second_peak_index, "angle": second_peak_value},
            "MSw": {"frame": msw_frame, "angle": msw_angle},
            "TSw": {"frame": Terminal_swing_frame, "angle": angle_data[corresponding_frame - 1]},
            "3rd Peak": {"frame": third_peak_index, "angle": third_peak_value},
        }


        # 將數據保存到一個CSV文件中
        events_df = pd.DataFrame.from_dict(gait_cycle_events, orient='index')
        events_df.to_csv(os.path.join(folder_name, "gait_cycle_events.csv"))

        print("所有關鍵事件的數據已保存到 gait_cycle_events.csv 文件中")
        import subprocess
        selected_csv=file_name
        file_name=os.path.join(folder_name, "gait_cycle_events.csv")
        video_path
        file_path=folder_name
        subprocess.run(['python', 'gait_segmentation+binary_background_processing+GEI_3_5_withoutROI.py', file_name,video_path,file_path])

    except:
        try:      
            print("condition_2:左膝關節最大flexion找出2個ISw，並依此等分切7張。(abnormal_gait/signal_problem)")
            #利用knee找周期(Iswing~Iswing)
            
            #有兩個假設可以選擇:(1)角度>23度，週期約1秒(基於PD收案病人特性最快步頻(cadance)而定，攝影機fps=1/30)。(2)相鄰2peaks(未定角度下限)，取足夠的張數即可(>8frames)，若需更改請將註解拿掉。
            #關鍵是若正常步態底線是25，那代表異常步態(特別是針對PD患者)可以降低標準。
            #'''
            #(1)設定兩相鄰大於23度的peak為initial swing，且步態週期大於25frame(約1秒)，若小於25張，就取下一個peak。
            from scipy.signal import argrelextrema
            angle_data = left_knee_angle_df['left_knee_angle'].values
            
            # Find local maxima indices
            peak_indices = argrelextrema(angle_data, np.greater)[0]
            peaks = angle_data[peak_indices]
            peaks_above_30 = peaks[peaks > 23]
            peak_indices_above_30 = peak_indices[peaks > 23]

            # Select the second and third peaks (assuming enough peaks exist)
            second_peak_index = peak_indices_above_30[1]  # Index of the second peak
            third_peak_index = peak_indices_above_30[2]   # Index of the third peak

            # 將索引值轉回對應到的frame數
            second_peak_index = frame_list[second_peak_index]
            third_peak_index = frame_list[third_peak_index]

            second_peak_value = peaks_above_30[1]         # Value of the second peak
            third_peak_value = peaks_above_30[2]          # Value of the third peak

            if third_peak_index - second_peak_index < 25:
                third_peak_index = frame_list[peak_indices_above_30[3]]
            if third_peak_index - second_peak_index < 25:
                third_peak_index = frame_list[peak_indices_above_30[4]]

            
            plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
                        #plt.scatter(peak_indices_above_30, peaks_above_30, color='yellow', marker='^', s=100, label='Peaks > 30')
            plt.scatter([second_peak_index, third_peak_index], [second_peak_value, third_peak_value], color='red', marker='s', s=200, label='2nd and 3rd Peaks')

            for i, peak in zip(peak_indices, peaks):
                plt.annotate(f'Peak {peak}', xy=(i, peak), xytext=(i, peak + 2),
                                         arrowprops=dict(facecolor='black', arrowstyle='->'),
                                         bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

            plt.annotate(f'2nd Peak {second_peak_value}', xy=(second_peak_index, second_peak_value), xytext=(second_peak_index, second_peak_value + 2),
                                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

            plt.annotate(f'3rd Peak {third_peak_value}', xy=(third_peak_index, third_peak_value), xytext=(third_peak_index, third_peak_value + 2),
                                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
            plt.title('Left Knee Angle Data with Peaks > 30')
            plt.xlabel('Index')
            plt.ylabel('Angle')
            plt.legend()
            plt.grid(True)
            plt.show()



            print("2nd Peak index:", second_peak_index)
            print("2nd Peak value:", second_peak_value)
            print("3rd Peak index:", third_peak_index)
            print("3rd Peak value:", third_peak_value)
            #'''
            #若需更改請將註解拿掉。
            '''           
            #(2)設定兩相鄰大於25度的peak為initial swing，且步態週期大於25frame(約1秒)
            from scipy.signal import argrelextrema
            angle_data = left_knee_angle_df['left_knee_angle'].values
            
            
            peak_indices = argrelextrema(angle_data, np.greater)[0]
            peaks = angle_data[peak_indices]

            # Select the second and third peaks (assuming enough peaks exist)
            second_peak_index = peak_indices[1]  # Index of the second peak
            third_peak_index = peak_indices[2]   # Index of the third peak

            # 將索引值轉回對應到的frame數
            second_peak_index = frame_list[second_peak_index]
            third_peak_index = frame_list[third_peak_index]

            second_peak_value = peaks[1]         # Value of the second peak
            third_peak_value = peaks[2]          # Value of the third peak


            if third_peak_index-second_peak_index<8:
                third_peak_index= peak_indices[3]
                third_value=peaks[3]
            
            plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
                        #plt.scatter(peak_indices_above_30, peaks_above_30, color='yellow', marker='^', s=100, label='Peaks > 30')
            plt.scatter([second_peak_index, third_peak_index], [second_peak_value, third_peak_value], color='red', marker='s', s=200, label='2nd and 3rd Peaks')

            for i, peak in zip(peak_indices, peaks):
                plt.annotate(f'Peak {peak}', xy=(i, peak), xytext=(i, peak + 2),
                                         arrowprops=dict(facecolor='black', arrowstyle='->'),
                                         bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

            plt.annotate(f'2nd Peak {second_peak_value}', xy=(second_peak_index, second_peak_value), xytext=(second_peak_index, second_peak_value + 2),
                                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

            plt.annotate(f'3rd Peak {third_peak_value}', xy=(third_peak_index, third_peak_value), xytext=(third_peak_index, third_peak_value + 2),
                                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
            plt.title('Left Knee Angle Data with Peaks > 30')
            plt.xlabel('Index')
            plt.ylabel('Angle')
            plt.legend()
            plt.grid(True)
            plt.show()



            print("2nd Peak index:", second_peak_index)
            print("2nd Peak value:", second_peak_value)
            print("3rd Peak index:", third_peak_index)
            print("3rd Peak value:", third_peak_value)
            
            '''
            
            delta_frame = abs(second_peak_index-third_peak_index)
            interval = int(delta_frame/8)
            IC_frame=second_peak_index+3*interval
            LR_frame=second_peak_index+4*interval
            MSt_frame=second_peak_index+5*interval
            TSt_frame=second_peak_index+6*interval
            preswing_frame=second_peak_index+7*interval
            mid_swing_frame = second_peak_index+interval
            Terminal_swing_frame = second_peak_index+2*interval
                
                        # 將步態數據保存到 CSV 文件中
                        #以下順序照正常步態週期排序，initial swing因為是程式切割步態的截斷點，因此有兩個。
            phase_list=["initial_contact", "loading_response", "mid_stance","terminal_stance",
                                    "preswing", "initial_swing_1", "mid_swing", "terminal_swing", "initial_swing_2"]
            final_frame_list=[IC_frame,LR_frame,MSt_frame,TSt_frame,preswing_frame,second_peak_index, mid_swing_frame,
                                          Terminal_swing_frame, third_peak_index]
            gait_cycle_df=pd.DataFrame({"phase":phase_list, "frame":final_frame_list})

                        # 指定文件名和保存路径
            file_name = os.path.join(folder_name, "gait_cycle_frames_relation.csv")
                        # 将 DataFrame 保存为 CSV 文件
            gait_cycle_df.to_csv(file_name, index=False)      
            import subprocess
            selected_csv=file_name
            video_path
            file_path=folder_name
            subprocess.run(['python', 'gait_segmentation+binary_background_processing+GEI_3_5_withoutROI.py', file_name,video_path,file_path])

        except:
            try:
                print("condition_2:右膝關節最大flexion找出2個ISw，並依此等分切7張")
                #利用knee找周期(Iswing~Iswing)
                            #利用knee找周期(Iswing~Iswing)
                #'''
                from scipy.signal import argrelextrema
                angle_data = right_knee_angle_df['right_knee_angle'].values
                
                # Find local maxima indices
                peak_indices = argrelextrema(angle_data, np.greater)[0]
                peaks = angle_data[peak_indices]
                peaks_above_30 = peaks[peaks > 23]
                peak_indices_above_30 = peak_indices[peaks > 23]

                # Select the second and third peaks (assuming enough peaks exist)
                second_peak_index = peak_indices_above_30[1]  # Index of the second peak
                third_peak_index = peak_indices_above_30[2]   # Index of the third peak

                # 將索引值轉回對應到的frame數
                second_peak_index = frame_list[second_peak_index]
                third_peak_index = frame_list[third_peak_index]

                second_peak_value = peaks_above_30[1]         # Value of the second peak
                third_peak_value = peaks_above_30[2]          # Value of the third peak

                if third_peak_index - second_peak_index < 25:
                    third_peak_index = frame_list[peak_indices_above_30[3]]
                if third_peak_index - second_peak_index < 25:
                    third_peak_index = frame_list[peak_indices_above_30[4]]

                
                plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
                            #plt.scatter(peak_indices_above_30, peaks_above_30, color='yellow', marker='^', s=100, label='Peaks > 30')
                plt.scatter([second_peak_index, third_peak_index], [second_peak_value, third_peak_value], color='red', marker='s', s=200, label='2nd and 3rd Peaks')

                for i, peak in zip(peak_indices, peaks):
                    plt.annotate(f'Peak {peak}', xy=(i, peak), xytext=(i, peak + 2),
                                             arrowprops=dict(facecolor='black', arrowstyle='->'),
                                             bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

                plt.annotate(f'2nd Peak {second_peak_value}', xy=(second_peak_index, second_peak_value), xytext=(second_peak_index, second_peak_value + 2),
                                         arrowprops=dict(facecolor='black', arrowstyle='->'),
                                         bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

                plt.annotate(f'3rd Peak {third_peak_value}', xy=(third_peak_index, third_peak_value), xytext=(third_peak_index, third_peak_value + 2),
                                         arrowprops=dict(facecolor='black', arrowstyle='->'),
                                         bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
                plt.title('Right Knee Angle Data with Peaks > 30')
                plt.xlabel('Index')
                plt.ylabel('Angle')
                plt.legend()
                plt.grid(True)
                plt.show()



                print("2nd Peak index:", second_peak_index)
                print("2nd Peak value:", second_peak_value)
                print("3rd Peak index:", third_peak_index)
                print("3rd Peak value:", third_peak_value)
                #'''
                '''
                from scipy.signal import argrelextrema

                # Use right knee angle data
                angle_data = right_knee_angle_df['right_knee_angle'].values

                peak_indices = argrelextrema(angle_data, np.greater)[0]
                peaks = angle_data[peak_indices]

                # Select the second and third peaks (assuming enough peaks exist)
                second_peak_index = peak_indices[1]  # Index of the second peak
                third_peak_index = peak_indices[2]   # Index of the third peak

                # 將索引值轉回對應到的frame數
                second_peak_index = frame_list[second_peak_index]
                third_peak_index = frame_list[third_peak_index]

                second_peak_value = peaks[1]         # Value of the second peak
                third_peak_value = peaks[2]          # Value of the third peak

                if third_peak_index - second_peak_index < 8:
                    third_peak_index = peak_indices[3]
                    third_peak_value=peaks[3]
                plt.plot(frame_list, angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
                plt.scatter([second_peak_index, third_peak_index], [second_peak_value, third_peak_value], color='red', marker='s', s=200, label='2nd and 3rd Peaks')

                for i, peak in zip(peak_indices, peaks):
                    plt.annotate(f'Peak {peak}', xy=(i, peak), xytext=(i, peak + 2),
                                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

                plt.annotate(f'2nd Peak {second_peak_value}', xy=(second_peak_index, second_peak_value), xytext=(second_peak_index, second_peak_value + 2),
                             arrowprops=dict(facecolor='black', arrowstyle='->'),
                             bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

                plt.annotate(f'3rd Peak {third_peak_value}', xy=(third_peak_index, third_peak_value), xytext=(third_peak_index, third_peak_value + 2),
                             arrowprops=dict(facecolor='black', arrowstyle='->'),
                             bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

                plt.title('Right Knee Angle Data with Peaks > 30')
                plt.xlabel('Index')
                plt.ylabel('Angle')
                plt.legend()
                plt.grid(True)
                plt.show()

                print("2nd Peak index:", second_peak_index)
                print("2nd Peak value:", second_peak_value)
                print("3rd Peak index:", third_peak_index)
                print("3rd Peak value:", third_peak_value)
                '''
                
                
                delta_frame = abs(second_peak_index - third_peak_index)
                interval = int(delta_frame / 8)
                IC_frame = second_peak_index + 3 * interval
                LR_frame = second_peak_index + 4 * interval
                MSt_frame = second_peak_index + 5 * interval
                TSt_frame = second_peak_index + 6 * interval
                preswing_frame = second_peak_index + 7 * interval
                mid_swing_frame = second_peak_index + interval
                Terminal_swing_frame = second_peak_index + 2 * interval

                # 將步態數據保存到 CSV 文件中
                # 以下順序照正常步態週期排序，initial swing因為是程式切割步態的截斷點，因此有兩個。
                phase_list = ["initial_contact", "loading_response", "mid_stance", "terminal_stance",
                              "preswing", "initial_swing_1", "mid_swing", "terminal_swing", "initial_swing_2"]
                final_frame_list = [IC_frame, LR_frame, MSt_frame, TSt_frame, preswing_frame, second_peak_index, mid_swing_frame,
                                    Terminal_swing_frame, third_peak_index]
                gait_cycle_df = pd.DataFrame({"phase": phase_list, "frame": final_frame_list})

                # 指定文件名和保存路径
                file_name = os.path.join(folder_name, "gait_cycle_frames_relation.csv")
                # 将 DataFrame 保存为 CSV 文件
                gait_cycle_df.to_csv(file_name, index=False)

                import subprocess
                selected_csv=file_name
                video_path
                file_path=folder_name
                subprocess.run(['python', 'gait_segmentation+binary_background_processing+GEI_3_5_withoutROI.py', file_name,video_path,file_path])

            except:
                try:      
                    print("condition_3(severe insufficient knee flexion):左膝關節最大flexion找出2個ISw，並依此等分切7張。(abnormal_gait/signal_problem)")
                    #利用knee找周期(Iswing~Iswing)
                    
                    #有兩個假設可以選擇:(1)角度>23度，週期約1秒(基於PD收案病人特性最快步頻(cadance)而定，攝影機fps=1/30)。(2)相鄰2peaks(未定角度下限)，取足夠的張數即可(>8frames)，若需更改請將註解拿掉。
                    #關鍵是若正常步態底線是25，那代表異常步態(特別是針對PD患者)可以降低標準。
                    #'''
                       
                    from scipy.signal import argrelextrema
                    angle_data = left_knee_angle_df['left_knee_angle'].values
                    
                    
                    peak_indices = argrelextrema(angle_data, np.greater)[0]
                    peaks = angle_data[peak_indices]

                    # Select the second and third peaks (assuming enough peaks exist)
                    second_peak_index = peak_indices[1]  # Index of the second peak
                    third_peak_index = peak_indices[2]   # Index of the third peak

                    # 將索引值轉回對應到的frame數
                    second_peak_index = frame_list[second_peak_index]
                    third_peak_index = frame_list[third_peak_index]

                    second_peak_value = peaks[1]         # Value of the second peak
                    third_peak_value = peaks[2]          # Value of the third peak


                    if third_peak_index-second_peak_index<8:
                        third_peak_index= peak_indices[3]
                        third_value=peaks[3]
                    
                    plt.plot(frame_list,angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
                                #plt.scatter(peak_indices_above_30, peaks_above_30, color='yellow', marker='^', s=100, label='Peaks > 30')
                    plt.scatter([second_peak_index, third_peak_index], [second_peak_value, third_peak_value], color='red', marker='s', s=200, label='2nd and 3rd Peaks')

                    for i, peak in zip(peak_indices, peaks):
                        plt.annotate(f'Peak {peak}', xy=(i, peak), xytext=(i, peak + 2),
                                                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                                                 bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

                    plt.annotate(f'2nd Peak {second_peak_value}', xy=(second_peak_index, second_peak_value), xytext=(second_peak_index, second_peak_value + 2),
                                             arrowprops=dict(facecolor='black', arrowstyle='->'),
                                             bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

                    plt.annotate(f'3rd Peak {third_peak_value}', xy=(third_peak_index, third_peak_value), xytext=(third_peak_index, third_peak_value + 2),
                                             arrowprops=dict(facecolor='black', arrowstyle='->'),
                                             bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))
                    plt.title('Left Knee Angle Data with Peaks > 30')
                    plt.xlabel('Index')
                    plt.ylabel('Angle')
                    plt.legend()
                    plt.grid(True)
                    plt.show()



                    print("2nd Peak index:", second_peak_index)
                    print("2nd Peak value:", second_peak_value)
                    print("3rd Peak index:", third_peak_index)
                    print("3rd Peak value:", third_peak_value)
                    
                    
                    
                    delta_frame = abs(second_peak_index-third_peak_index)
                    interval = int(delta_frame/8)
                    IC_frame=second_peak_index+3*interval
                    LR_frame=second_peak_index+4*interval
                    MSt_frame=second_peak_index+5*interval
                    TSt_frame=second_peak_index+6*interval
                    preswing_frame=second_peak_index+7*interval
                    mid_swing_frame = second_peak_index+interval
                    Terminal_swing_frame = second_peak_index+2*interval
                        
                                # 將步態數據保存到 CSV 文件中
                                #以下順序照正常步態週期排序，initial swing因為是程式切割步態的截斷點，因此有兩個。
                    phase_list=["initial_contact", "loading_response", "mid_stance","terminal_stance",
                                            "preswing", "initial_swing_1", "mid_swing", "terminal_swing", "initial_swing_2"]
                    final_frame_list=[IC_frame,LR_frame,MSt_frame,TSt_frame,preswing_frame,second_peak_index, mid_swing_frame,
                                                  Terminal_swing_frame, third_peak_index]
                    gait_cycle_df=pd.DataFrame({"phase":phase_list, "frame":final_frame_list})

                                # 指定文件名和保存路径
                    file_name = os.path.join(folder_name, "gait_cycle_frames_relation.csv")
                                # 将 DataFrame 保存为 CSV 文件
                    gait_cycle_df.to_csv(file_name, index=False)      
                    import subprocess
                    selected_csv=file_name
                    video_path
                    file_path=folder_name
                    subprocess.run(['python', 'gait_segmentation+binary_background_processing+GEI_3_5_withoutROI.py', file_name,video_path,file_path])

                except:
                    try:
                        print("condition_3(severe insufficient knee flexion):右膝關節最大flexion找出2個ISw，並依此等分切7張")
                        #利用knee找周期(Iswing~Iswing)
                                    #利用knee找周期(Iswing~Iswing)
                    
                        
                        from scipy.signal import argrelextrema

                        # Use right knee angle data
                        angle_data = right_knee_angle_df['right_knee_angle'].values

                        peak_indices = argrelextrema(angle_data, np.greater)[0]
                        peaks = angle_data[peak_indices]

                        # Select the second and third peaks (assuming enough peaks exist)
                        second_peak_index = peak_indices[1]  # Index of the second peak
                        third_peak_index = peak_indices[2]   # Index of the third peak

                        # 將索引值轉回對應到的frame數
                        second_peak_index = frame_list[second_peak_index]
                        third_peak_index = frame_list[third_peak_index]

                        second_peak_value = peaks[1]         # Value of the second peak
                        third_peak_value = peaks[2]          # Value of the third peak

                        if third_peak_index - second_peak_index < 8:
                            third_peak_index = peak_indices[3]
                            third_peak_value=peaks[3]
                        plt.plot(frame_list, angle_data, label='Angle Data', marker='o', linestyle='-', color='b')
                        plt.scatter([second_peak_index, third_peak_index], [second_peak_value, third_peak_value], color='red', marker='s', s=200, label='2nd and 3rd Peaks')

                        for i, peak in zip(peak_indices, peaks):
                            plt.annotate(f'Peak {peak}', xy=(i, peak), xytext=(i, peak + 2),
                                         arrowprops=dict(facecolor='black', arrowstyle='->'),
                                         bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

                        plt.annotate(f'2nd Peak {second_peak_value}', xy=(second_peak_index, second_peak_value), xytext=(second_peak_index, second_peak_value + 2),
                                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

                        plt.annotate(f'3rd Peak {third_peak_value}', xy=(third_peak_index, third_peak_value), xytext=(third_peak_index, third_peak_value + 2),
                                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                                     bbox=dict(boxstyle='round,pad=0.3', edgecolor='black', facecolor='white'))

                        plt.title('Right Knee Angle Data with Peaks > 30')
                        plt.xlabel('Index')
                        plt.ylabel('Angle')
                        plt.legend()
                        plt.grid(True)
                        plt.show()

                        print("2nd Peak index:", second_peak_index)
                        print("2nd Peak value:", second_peak_value)
                        print("3rd Peak index:", third_peak_index)
                        print("3rd Peak value:", third_peak_value)                        
                        
                        delta_frame = abs(second_peak_index - third_peak_index)
                        interval = int(delta_frame / 8)
                        IC_frame = second_peak_index + 3 * interval
                        LR_frame = second_peak_index + 4 * interval
                        MSt_frame = second_peak_index + 5 * interval
                        TSt_frame = second_peak_index + 6 * interval
                        preswing_frame = second_peak_index + 7 * interval
                        mid_swing_frame = second_peak_index + interval
                        Terminal_swing_frame = second_peak_index + 2 * interval

                        # 將步態數據保存到 CSV 文件中
                        # 以下順序照正常步態週期排序，initial swing因為是程式切割步態的截斷點，因此有兩個。
                        phase_list = ["initial_contact", "loading_response", "mid_stance", "terminal_stance",
                                      "preswing", "initial_swing_1", "mid_swing", "terminal_swing", "initial_swing_2"]
                        final_frame_list = [IC_frame, LR_frame, MSt_frame, TSt_frame, preswing_frame, second_peak_index, mid_swing_frame,
                                            Terminal_swing_frame, third_peak_index]
                        gait_cycle_df = pd.DataFrame({"phase": phase_list, "frame": final_frame_list})

                        # 指定文件名和保存路径
                        file_name = os.path.join(folder_name, "gait_cycle_frames_relation.csv")
                        # 将 DataFrame 保存为 CSV 文件
                        gait_cycle_df.to_csv(file_name, index=False)

                        import subprocess
                        selected_csv=file_name
                        video_path
                        file_path=folder_name
                        subprocess.run(['python', 'gait_segmentation+binary_background_processing+GEI_3_5_withoutROI.py', file_name,video_path,file_path])
                    except:
                        print("detection failure")
                            

                    
                
                
            
            
            
            
