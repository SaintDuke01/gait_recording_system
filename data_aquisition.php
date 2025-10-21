<html>
<head>
  <meta http-equiv="content-type" content="text/html; charset=utf-8">
  <title>資料獲取</title>
  <link rel="stylesheet" href="./css/menu.css">
  <link rel="stylesheet" href="./css/mystyle.css">
  <style>
/* CSS的註解
  px：絕對單位，代表螢幕中每個「點」( pixel )。
  em：相對單位，每個子元素透過「倍數」乘以父元素的 px 值。
  rem：相對單位，每個元素透過「倍數」乘以根元素的 px 值。
  %：相對單位，每個子元素透過「百分比」乘以父元素的 px 值。
*/
label {
  display: block;
  font: 1rem 'Fira Sans', sans-serif;
  color: black;
}

input, label {
  margin: 1rem 0;
}

input[type=button], input[type=submit], input[type=reset] {
  background-color: #04AA6D;
  border: none;
  color: white;
  padding: 12px 28px;
  text-decoration: none;
  margin: 4px 2px;
  cursor: pointer;
  font-size: 18px;

}
</style>
</head>


<body>
<h2>病人步態數據輸入</h2>
<?php
  
//顯示主功能選單
include("menu_bar.html");
?>
<div style="height:900px">

<form action="form4.php" method="post">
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






</body>
</html>
