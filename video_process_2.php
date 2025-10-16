
<?php
  header('Content-Type: application/json');

  if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $path = $_POST["inputPath"];
    $outputPath = $_POST["outputPath"];


    //檔案以上船完畢，再來開啟python分析。
    $python = "C:\Users\user\AppData\Local\Programs\Thonny\python.exe";
    //$script =  "C:\Users\user\Desktop\skeleton_video_skeloton_background_processing_4_1.py";
    $script="C:\Users\user\Desktop\高醫醫資\論文\程式\前處理\程式\不考慮z\auto_analysis_2-3\skeleton_video_skeloton_background_processing_4_1.py";
    // 確保路徑中空白與特殊符號被處理
    //$command = escapeshellcmd("$python $script ");

    $command = escapeshellcmd("$python $script \"$path\" \"$outputPath\"");
    // 執行命令，取得輸出
    $output = shell_exec($command);

    // 顯示結果
    echo json_encode(["message" => "已分析",
    "path" => $path,
    "output" => $outputPath,
    "result" => $output
    ]);}

  
?>

