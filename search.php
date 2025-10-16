<?php
//要搜尋的姓名
$search_name = $_POST['name'];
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
if ($_SERVER["REQUEST_METHOD"]=="POST"){
  $name=$_POST['name'];
      
  //利用implode來接checkbox的資料

  // 準備 SQL 查詢語句
  $sql_1 = "SELECT name, gait FROM `gait_1` WHERE `name` = '$name'";
  //$sql_1 = "SELECT * FROM `gait_1`";
  $result = $conn->query($sql_1);

  $found = false;

  if($result!=NULL){
    while ($row = $result->fetch_assoc()) {
      echo implode("、",$row);
      echo "、";

      }
      $found = true;

    }
  else{
      echo "找不到名為 '" . $search_name . "' 的員工。";
      }

          // 關閉資料庫連接
      $conn->close();}
 