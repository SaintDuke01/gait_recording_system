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
  if ($bmiValue > 35) {
    $status = "<font color=#ff0000>重度肥胖</font>";
    $GLOBALS["s1"]++; //取得全域變數
  } elseif ($bmiValue > 30) {
    $status = "<font color=#ff0000>中度肥胖</font>";
    $GLOBALS["s2"]++; //取得全域變數
  } elseif ($bmiValue > 27) {
    $status = "<font color=#ff0000>輕度肥胖</font>";
    $GLOBALS["s3"]++; //取得全域變數
  } elseif ($bmiValue > 24) {
    $status = "<font color=#ff0000>體重過重</font>";
    $GLOBALS["s4"]++; //取得全域變數
  } elseif ($bmiValue >= 18.5) {
    $status = "<font color=#0000ff>體重標準</font>";
    $GLOBALS["s5"]++; //取得全域變數
  } else {
    $status = "<font color=#00ff00>體重太輕</font>";
    $GLOBALS["s6"]++; //取得全域變數
  }
  return $status;
}  

//顯示主功能選單
include("menu_bar.html");

//宣告以下 6 個全域變數
$s1 = 0;
$s2 = 0;
$s3 = 0;
$s4 = 0;
$s5 = 0;
$s6 = 0;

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
    $status = getBMIStatus($bmi);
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
  echo "* 重度肥胖：$s1  * 中度肥胖：$s2  * 輕度肥胖：$s3  ";
  echo "* 體重過重：$s4  * 體重標準：$s5  * 體重太輕：$s6";
} else {
  echo "未找到有效的 height 及 weight 數據";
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
			{y: <?php echo ($s1/$count)*100; ?>, label: "重度肥胖"},
			{y: <?php echo ($s2/$count)*100; ?>, label: "中度肥胖"},
			{y: <?php echo ($s3/$count)*100; ?>, label: "輕度肥胖"},
			{y: <?php echo ($s4/$count)*100; ?>, label: "體重過重"},
			{y: <?php echo ($s5/$count)*100; ?>, label: "體重標準"},
			{y: <?php echo ($s6/$count)*100; ?>, label: "體重太輕"}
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

