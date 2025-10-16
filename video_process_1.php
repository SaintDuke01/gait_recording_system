
<?php
  header('Content-Type: application/json');

  if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_FILES['video'])) {
    $uploadDir = 'uploads/';
    $outputDir = 'outputs/';
    if (!is_dir($uploadDir)) mkdir($uploadDir);
    if (!is_dir($outputDir)) mkdir($outputDir);
      //echo json_encode(["message" => "上傳成功"]); 
      
      
    

    $videoPath = $uploadDir . basename($_FILES['video']['name']);
    if (move_uploaded_file($_FILES['video']['tmp_name'], $videoPath)) {
      echo json_encode(["message" =>"檔案已上傳成功",
      "path" => "$videoPath",
      "outputPath" => "$outputDir"]);
    } else {
      echo json_encode(["message" => "檔案上傳失敗"]);
    }}
    //檔案以上船完畢，再來開啟python分析。
    //$python = "C:\Users\user\AppData\Local\Programs\Thonny\python.exe";
    //$script =  "C:\Users\user\Desktop\高醫醫資\論文\程式\前處理\程式\不考慮z\auto_analysis_2-3\skeleton_video_skeloton_background_processing_4_UI.py";
    // 確保路徑中空白與特殊符號被處理
    //$command = escapeshellcmd("$python $script ");

    // 執行命令，取得輸出
    //$output = shell_exec($command);

    // 顯示結果
    //echo "<pre>$output</pre>";
  
?>

