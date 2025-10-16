<html>
<head>
  <meta http-equiv="content-type" content="text/html; charset=utf-8">
  <title>統計病人步態數據</title>
  <link rel="stylesheet" href="./css/menu.css">
  <link rel="stylesheet" href="./css/mystyle.css">
</head>

<body>
<h2>統計病人步態數據</h2>
<?php
  //自訂函數：依據生日計算年齡
  function getAge($dob) {
    // Set the birthday as a string in the format "YYYY-MM-DD"
    $birthday = $dob;

    // Calculate the age
    $age = date_diff(date_create($birthday), date_create('today'))->y;
    return $age;
  }
  
  //自訂函數：依據生理性別、身高、體重、年齡計算 BMR
  function getBMR($gender,$height,$weight,$age) {
    if ($gender == "M") {
      $bmr = (13.7*$weight)+(5*$height*2.54)-(6.8*$age)+66;
    } else {
      $bmr = (9.6*$weight)+(1.8*$height*2.54)-(4.7*$age)+655;
    }
    return $bmr;
  }    
  

//顯示主功能選單
include("menu_bar.html");
?>

<br><br>
<table id="bmr">
  <!-- 表格表頭 -->
  <tr>   
    <th>ID</th><th>姓名</th><th>侯葉量表</th><th>髖關節</th><th>膝關節</th>
    <th>踝關節</th><th>步態</th>
  </tr>
  <!-- 資料內容 -->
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

$count=0;
$sql = "SELECT * FROM `gait_1`";
$result = $conn->query($sql);
if($result!=NULL){
  while ($row = $result->fetch_assoc()) {
    $ID= $row['id'];
    $name= $row['name'];
    $h_y= $row['h_y'];
    $hip= $row['hip'];
    $knee= $row['knee'];
    $ankle= $row['ankle'];
    $gait= $row['gait'];
    echo "<tr>";
    echo "<td>$ID</td>";
    echo "<td>$name</td>";
    echo "<td>$h_y</td>";
    echo "<td>$hip</td>";
    echo "<td>$knee</td>";
    echo "<td>$ankle</td>";
    echo "<td>$gait</td>";
    $count++;
  }}else{
    echo "<p>no data</p>";
  }
   
?>
</table>
</body>
</html>

