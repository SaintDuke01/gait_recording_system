<html>
<head>
  <meta http-equiv="content-type" content="text/html; charset=utf-8">
  <title>輸入身高、體重的 HTML 程式</title>
  <link rel="stylesheet" href="./css/mystyle.css">
  <link rel="stylesheet" href="./css/mystyle.css">

<script>
function updateDays() {
  var year = parseInt(document.getElementById("dob_year").value);
  var month = parseInt(document.getElementById("dob_month").value);
  var daySelect = document.getElementById("dob_day");
  daySelect.innerHTML = '';  //清空之前的日期選項
  
  var daysInMonth = 31;  //預設每個月都是31天
  
  //根據月份設定每月的天數
  if (month == 2) {
    //2月份，根據閏年來確定天數
    if ((year % 4 == 0 && year % 100 != 0) || year % 400 == 0) {
      daysInMonth = 29;  //閏年2月有29天
    } else {
      daysInMonth = 28;  //平年2月有28天
    }
  } else if (month == 4 || month == 6 || month == 9 || month == 11) {
    daysInMonth = 30;  //4、6、9、11月有30天
  }
  
  // 動態產生日期選項
  for (var i = 1; i <= daysInMonth; i++) {
    var option = document.createElement("option");
    option.text = i;
    option.value = i;
    daySelect.add(option);
  }
}

//網頁載入時更新日期選項
window.onload = function() {
  updateDays();
};
</script> 
</head>
  
<body>
<h2>HTML 表單：輸入基本資料與身高、體重</h2>
<?php
  //顯示主功能選單
  include("menu_bar.html");
?>
<br><br>


<div style="height:900px">

   <?php
   function BMI_calculator($a,$b){
    $weight=$a;
    $height=$b;
    $BMI=$weight/pow($height,2);
    $BMI=round($BMI,1);
    echo $BMI;
    return $BMI;
   }
   if ($_SERVER["REQUEST_METHOD"]=="POST"){

    $name=$_POST['pt_name'];
    $h_y=$_POST['h_y'];
    //利用implode來接checkbox的資料
    $hip=implode('/',$_POST["hip"]);
    $knee=implode('/',$_POST['knee']);
    $ankle=implode('/', $_POST['ankle']);
    $gait_deviation=implode('/',$_POST["gait"]);
    $action=$_POST['action'];
    if($action=="evaluate_ankle"){
      echo "Please " .$action.".";
      echo "<br>";
      echo "the condition of ankle is ";
      echo "$ankle";
      echo "<br>";
      echo "the gait is ";
      echo "$gait_deviation";
    }elseif($action=="evaluate_knee"){
      echo "Please " .$action.".";
      echo "<br>";
      echo "the condition of knee is ";
      echo "$knee";
      echo "<br>";
      echo "the gait is ";
      echo "$gait_deviation";
    }elseif($action=="evaluate_hip"){
      echo "Please " .$action.".";
      echo "<br>";
      echo "the condition of hip is ";
      echo "$hip";
      echo "<br>";
      echo "the gait is ";
      echo "$gait_deviation";
    }else{
      echo "Please " .$action.".";
      echo "<br>";
      echo "This patient's overall condition: ";
      echo "<br>";
      echo "1. condition of hip: ";
      echo "$hip";
      echo "<br>";
      echo "2. condition of knee: ";
      echo "$knee";
      echo "<br>";
      echo "3. condition of ankle: ";
      echo "$ankle";
      echo "<br>";
      echo "gait deviation is : ";
      echo "$gait_deviation";
    }    
  }

  // 連接 MySQL 資料庫
  $servername = "localhost";
  $username = "root";
  $password = "";
  $dbname = "gait_1";
  
  $conn = new mysqli($servername, $username, $password, $dbname);
  
  // 檢查連接是否成功
  if ($conn->connect_error) {
      die("連接失敗: " . $conn->connect_error);
  }
  
  // 準備 SQL 查詢語句
  $sql = "INSERT INTO gait_1 (name, h_y, hip, knee, ankle, gait)
    VALUES ('$name', '$h_y' , '$hip' , '$knee' , '$ankle' , '$gait_deviation');
    ";
  $result = $conn->query($sql);
  
  // 檢查查詢結果
  if ($result==true) {
      // 輸出每一行資料
      //while ($row = $result->fetch_assoc()) {
       //   echo "<option value='" . $row["dept_id"] . "'>" . $row["dept_title"] . "</option>";
       echo "<br>";
       echo "新增成功";
      
  } else {
      echo "Error: " . $sql . "<br>" . $conn->error;
  }    
  // 關閉資料庫連接
  $conn->close();
    
    ?>
  



   </div>
   <h2>上傳影片取得多張圖片</h2>
   <input type="file" id="videoInput" accept="video/*">
   <button onclick="uploadVideo()">上傳</button>
</div>
</body>
</html>
