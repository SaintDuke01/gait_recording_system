<html>
<head>
  <meta http-equiv="content-type" content="text/html; charset=utf-8">
  <title>統計病人步態數據</title>
  <link rel="stylesheet" href="./css/menu.css">
  <link rel="stylesheet" href="./css/mystyle.css"> 
</head>

<body>
<h2>統計病人步態數據 (繪製圓形圖)</h2>
<?php
//自訂函數：計算 BMI 值
function getBMI($height, $weight) {
  $bmi = round($weight/pow($height/100, 2), 1);
  return $bmi;
}

//將步態的狀態改成不同顏色
function getGaitStatus($gaitValue) {
  global $status;
  if ($gaitValue=="crouch gait") {
    $status[0][1] += 1;
  } elseif ($gaitValue=="buckling") {
    $status[1][1] += 1;
  } elseif ($gaitValue=="freezing") {
    $status[2][1] += 1;
  } elseif ($gaitValue=="difficult to brake") {
    $status[3][1] += 1;
  } else{
    $status[4][1] += 1;
  }
  return $status;
  
}


//顯示主功能選單
include("menu_bar.html");

//建立一個名為 $status 的全域變數：二維陣列(2D Array)
     

global $status;
$status = array(
  array("crouch gait", 0),
  array("buckling gait", 0),
  array("freezing gait", 0),
  array("difficult to brake", 0),
  array("combination", 0)
);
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
$count = 0;
$sql_1 = "SELECT * FROM `gait_1`";
$result = $conn->query($sql_1);
if($result!=NULL){
  while ($row = $result->fetch_assoc()) {
    $gaitSatus=getGaitStatus($row['gait']);
    getGaitStatus($gaitSatus);
    $count++;
  }}else{
    echo "<p>no data</p>";
  }
//讀取文件內容並將每行分割成數組


?>

<br>

<?php
//計算平均值
if ($count > 0) {

  for ($x=0; $x<=count($status)-1; $x++) {
    echo $status[$x][0]."：".$status[$x][1]."　";
  }
} else {
  echo "* 沒有找到有效的數據";
}
?>

<br><br>
<script>
window.onload = function() {
var chart = new CanvasJS.Chart("chartContainer", {
	theme: "light2",  // "light1", "light2", "dark1", "dark2"
	exportEnabled: true,
	animationEnabled: true,
	title: {
		text: "病人步態統計"
	},
	data: [{
		type: "pie",
		startAngle: 25,
        yValueFormatString: "##0.00\"%\"",
		toolTipContent: "<b>{label}</b>: {y}%",
		showInLegend: "true",
		legendText: "{label}",
		indexLabelFontSize: 16,
		indexLabel: "{label} - {y}%",
		dataPoints: [
            <?php

              //建立 BMI 每種狀況的：名稱 & 人數
              for ($x=0; $x<=count($status)-1; $x++) {
                echo "{y: ".($status[$x][1]/$count)*100;
                echo ", label: ";
                echo "'".$status[$x][0]."'},";
              }
            ?>            
		]
	}]
});
chart.render();
}
</script>
<script type="text/javascript" src="https://canvasjs.com/assets/script/canvasjs.min.js"></script>
<div id="chartContainer" style="height: 450px; width: 80%; margin: 0 auto;"></div></body>
</html>

