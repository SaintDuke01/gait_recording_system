<html>
<head>
  <meta http-equiv="content-type" content="text/html; charset=utf-8">
  <title>統計員工 BMI 數據</title>
  <link rel="stylesheet" href="./css/menu.css">
  <link rel="stylesheet" href="./css/mystyle.css"> 
</head>

<body>
<h2>統計員工 BMI 狀態 (繪製圓形圖)</h2>
<?php
//自訂函數：計算 BMI 值
function getBMI($height, $weight) {
  $bmi = round($weight/pow($height/100, 2), 1);
  return $bmi;
}

//自訂函數：判斷 BMI 值的評定結果
function getBMIStatus($bmiValue) {
  //使用 global 關鍵字聲明 $status 為全域變數
  global $status;
  if ($bmiValue > 35) {
    $status[0][1] += 1;
  } elseif ($bmiValue > 30) {
    $status[1][1] += 1;  
  } elseif ($bmiValue > 27) {
    $status[2][1] += 1; 
  } elseif ($bmiValue > 24) {
    $status[3][1] += 1; 
  } elseif ($bmiValue >= 18.5) {
    $status[4][1] += 1; 
  } else {
    $status[5][1] += 1; 
  }
  //return $status;
}  

//顯示主功能選單
include("menu_bar.html");

//建立一個名為 $status 的全域變數：二維陣列(2D Array)
global $status;
$status = array(
  array("重度肥胖", 0),
  array("中度肥胖", 0),
  array("輕度肥胖", 0),
  array("體重過重", 0),
  array("體重標準", 0),
  array("體重太輕", 0)
);

//讀取文件內容並將每行分割成數組
$lines = file("employee.txt", FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES);

$total_height = 0;
$total_weight = 0;
$count = 0;
?>

<br>
<?php
//反覆每一列，計算 height、weight 的總和及有效數量
foreach ($lines as $line_data) {
  //將每行按逗號分割為數組
  $data = explode(',', $line_data);
  //確保數組中有足夠的元素
  if (count($data) >= 2) {     
    $height = number_format(floatval($data[8]), 1);  //將 height 字段轉換為浮點數
    $total_height += $height;
    $weight = number_format(floatval($data[9]), 1);  //將 weight 字段轉換為浮點數
    $total_weight += $weight;  
    $bmi = number_format(getBMI($height, $weight), 1);
    //$status = getBMIStatus($bmi);
    getBMIStatus($bmi);
    $count++;
  }
}
?>
<br>

<?php
//計算平均值
if ($count > 0) {
  $average_height = round($total_height/$count, 1);
  $average_weight = round($total_weight/$count, 1);
  echo "1. 身高的平均值為：" . $average_height . " 公分";
  echo "<br>";
  echo "2. 體重的平均值為：" . $average_weight . " 公斤";
  echo "<br>";  
  echo $status[0][0]."：".$status[0][1]."　";
  echo $status[1][0]."：".$status[1][1]."　";
  echo $status[2][0]."：".$status[2][1]."　";
  echo $status[3][0]."：".$status[3][1]."　"; 
  echo $status[4][0]."：".$status[4][1]."　";
  echo $status[5][0]."：".$status[5][1]."　";
} else {
  echo "* 沒有找到有效的 height 及 weight 數據";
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
		text: "員工 BMI 狀態統計"
	},
	data: [{
		type: "pie",
		startAngle: 25,
		toolTipContent: "<b>{label}</b>: {y}%",
		showInLegend: "true",
		legendText: "{label}",
		indexLabelFontSize: 16,
		indexLabel: "{label} - {y}%",
		dataPoints: [
			{y: <?php echo ($status[0][1]/$count)*100; ?>, label: <?php echo "'".$status[0][0]."'"; ?>},
			{y: <?php echo ($status[1][1]/$count)*100; ?>, label: <?php echo "'".$status[1][0]."'"; ?>},
			{y: <?php echo ($status[2][1]/$count)*100; ?>, label: <?php echo "'".$status[2][0]."'"; ?>},
			{y: <?php echo ($status[3][1]/$count)*100; ?>, label: <?php echo "'".$status[3][0]."'"; ?>},
			{y: <?php echo ($status[4][1]/$count)*100; ?>, label: <?php echo "'".$status[4][0]."'"; ?>},
			{y: <?php echo ($status[5][1]/$count)*100; ?>, label: <?php echo "'".$status[5][0]."'"; ?>}
		]
	}]
});
chart.render();
}
</script>
<script type="text/javascript" src="https://canvasjs.com/assets/script/canvasjs.min.js"></script>
<div id="chartContainer" style="height: 450px; width: 80%;"></div>
</body>
</html>

