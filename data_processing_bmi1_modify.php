<html>
<head>
  <meta http-equiv="content-type" content="text/html; charset=utf-8">
  <title>統計病人步態數據</title>
  <link rel="stylesheet" href="./css/menu.css">
  <link rel="stylesheet" href="./css/mystyle.css">
</head>

<body>
<h2>顯示病人步態數據</h2>
<?php
//自訂函數：計算 BMI 值
function getBMI($height, $weight) {
  $bmi = round($weight/pow($height/100, 2), 1);
  return $bmi;
}

//自訂函數：判斷 BMI 值的評定結果
function getBMIStatus($bmiValue) {
  if ($bmiValue > 35) {
    $status = "<font color=#ff0000>重度肥胖</font>";
  } elseif ($bmiValue > 30) {
    $status = "<font color=#ff0000>中度肥胖</font>";
  } elseif ($bmiValue > 27) {
    $status = "<font color=#ff0000>輕度肥胖</font>";
  } elseif ($bmiValue > 24) {
    $status = "<font color=#ff0000>體重過重</font>";
  } elseif ($bmiValue >= 18.5) {
    $status = "<font color=#0000ff>體重標準</font>";
  } else {
    $status = "<font color=#00ff00>體重太輕</font>";
  }
  return $status;
}
 
//將步態的狀態改成不同顏色
function getGaitStatus($gaitValue) {
  if ($gaitValue=="crouch gait") {
    $status = "<font color=#ff0000>crouch gait</font>";
  } elseif ($gaitValue=="buckling") {
    $status = "<font color=#00ff00>buckling gait</font>";
  } elseif ($gaitValue=="freezing") {
    $status = "<font color=#ff0003>freezing gait</font>";
  } elseif ($gaitValue=="difficult to brake") {
    $status = "<font color=#ff0004>difficult to brake</font>";
  } else{
    $status = "<font color=#0000ff>".$gaitValue."</font>";
  }
  return $status;
}
  //自訂函數：依據生日計算年齡
  function getAge($dob) {
    // Set the birthday as a string in the format "YYYY-MM-DD"
    $birthday = $dob;

    // Calculate the age
    $age = date_diff(date_create($birthday), date_create('today'))->y;
    return $age;
  } 
  

//顯示主功能選單
include("menu_bar.html");
?>

<br>
<br>

<?php
  global $modifying_btn_id;
  if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if($_POST["modifying_btn"]!=null){
    $modifying_btn_id = $_POST["modifying_btn"];
    //echo $modifying_btn_id;
    }
  
    }

  
?>

<div id="modifying_area">
  <p>
    請依據新的資料修改表格。
  </p>
  <form id="modifying_form" action="data_processing_bmi1_modify_2.php" method="post">
    <label for="pt_name">patient's name</label>
    <input type="text" id="pt_name" name="pt_name" required>
    <br> 
    Horn_Yale's scale
    <input type="radio" name="h_y" value="1" required>1
    <input type="radio" name="h_y" value="2" required>2
    <input type="radio" name="h_y" value="3" required>3
    <input type="radio" name="h_y" value="4" required>4
    <input type="radio" name="h_y" value="5" required>5
    <br>   
    hip_status
    <br>
    <input type="checkbox" name="hip[]" value = "ROM limitation">ROM limitation
    <input type="checkbox" name="hip[]" value="insufficient muscle strength">insufficient muscle strength
    <input type="checkbox" name="hip[]" value="WNL">WNL
    <input type="checkbox" name="hip[]" value="others">others
    <br>   
    knee_status
    <br>
    <input type="checkbox" name="knee[]" value = "ROM limitation">ROM limitation
    <input type="checkbox" name="knee[]" value="insufficient muscle strength">insufficient muscle strength
    <input type="checkbox" name="knee[]" value="WNL">WNL
    <input type="checkbox" name="knee[]" value="others">others
    <br>
    ankle_status
    <br>
    <input type="checkbox" name="ankle[]" value = "ROM limitation">ROM limitation
    <input type="checkbox" name="ankle[]" value="insufficient muscle strength">insufficient muscle strength
    <input type="checkbox" name="ankle[]" value="WNL">WNL
    <input type="checkbox" name="ankle[]" value="others">others
    <br>
    gait_deviation
    <br>
    <input type="checkbox" name="gait[]" value = "crouch gait">crouch gait
    <input type="checkbox" name="gait[]" value="buckling">buckling
    <input type="checkbox" name="gait[]" value="freezing">freezing
    <input type="checkbox" name="gait[]" value="difficult to brake">difficult to brake


    <br>
    <input type="submit" name="action" value="evaluate_ankle">
    <input type="submit" name="action" value="evaluate_knee">
    <input type="submit" name="action" value="evaluate_hip">
    <input type="submit" name="action" value="evaluate_all">

</form>

<script>
//增加隱藏欄位
//AJAX: FormData.append
//表單: hidden 欄位
document.querySelector("#modifying_form").addEventListener("submit", function() {
  let hidden = document.createElement("input");
  hidden.type = "hidden";
  hidden.name = "modifying_btn";
  hidden.value = "<?php
    echo $modifying_btn_id;
  ?>";
  this.appendChild(hidden); 
});
</script>


</div>



<div id="result_2">
  <?php
      // 檢查是否有 POST 請求提交
      $servername = "localhost";
      $username = "root";
      $password = "";
      $dbname = "gait_1";
      
      $conn = new mysqli($servername, $username, $password, $dbname);
      
      // 檢查連接是否成功
      if ($conn->connect_error) {
          die("連接失敗: " . $conn->connect_error);
      }
      //使用一般查詢資料庫，非ajax技術

      // 準備 SQL 查詢語句
      $sql_1 = "SELECT * FROM `gait_1`";
      $result = $conn->query($sql_1);
      echo "<table  border='1' width = '80%'>";
      echo "<tr bgcolor='#00008B'>";
      echo "<th><font color='yellow'>name</font></th>";
      echo "<th><font color='yellow'>gait</font></th>";
      echo "<th><font color='yellow'>data process</font></th>";
      echo "</tr>";
      $loop = 1;

      if($result!=NULL){
        while ($row = $result->fetch_assoc()) {
          $gaitSatus=getGaitStatus($row['gait']);
            if ($loop % 2 == 0) {
              echo "<tr align='center' bgcolor='#F2F2F2'>";
              } else {
              echo "<tr align='center'>";
            }
          echo "<td>".$row['name']."</td>";
          echo "<td>".$gaitSatus."</td>";
          echo "<td>";
          echo "<form id='data_deleting' action='data_processing_bmi1_delete.php' method='post'>";
          echo "<button type=submit name=deleting_btn value=".$row['id']." id=".$row['id']."_d class=deleting_btn>delete</button>";
          echo "</form>";
          echo "<form id='data_modifying' action='data_processing_bmi1_modify.php' method='post'>";
          echo "<button type=submit name=modifying_btn value=".$row['id']." id=".$row['id']."_m class=modifying_btn onclick=modifying_btn(".$row['id'].") >modify</button>";
          echo "</form>";
          echo "</td>";

          echo "</tr>";
          $loop++;

          
      }}else{
        echo "<p>no data</p>";
      }
      echo "</table>";
      
          // 關閉資料庫連接
      $conn->close();
      ?>
</div>
<script>
  function deleting_btn(id){


  }
</script>

<br>

</body>
</html>

