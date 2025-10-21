<html>
<head>
  <meta http-equiv="content-type" content="text/html; charset=utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Employee Search</title>
  <link rel="stylesheet" href="./css/mystyle.css">
  <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js"></script>
</head>

<body>
<h2>查詢病人資料 (使用 AJAX 技術)</h2>
<?php
  //顯示主功能選單
  include("menu_bar.html");
?>
<br><br>

<form id="searchForm" method="post">
  <label for="name">選擇病人:</label>
  <select id="name" name="name">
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
    
    // 準備 SQL 查詢語句
    $sql = "SELECT name FROM `gait_1`;";
    $result = $conn->query($sql);
    while ($row = $result->fetch_assoc()) {
        echo "<option value='".$row['name']."'>".$row['name']."</option>";
    }
     

        // 關閉資料庫連接
    $conn->close();
    ?>
  </select>
  <button type="submit"> 查詢資料 </button>
</form>

<br>


<div id="displaying_text"></div>

<div id="result"></div>

<script>
  const array = [];
  var a = document.getElementById("typing_text");
  var b = document.getElementById("displaying_text");
  var btn = document.getElementById("btn");
  var delete_btn = document.getElementsByClassName("deleting");
  var html ="";
  var html_2="";
  function displaying_text(){
    var html ="";
    array.push(document.getElementById("typing_text").value);
    for(var i=0; i<array.length;i++){
      html += "<li>"+ array[i] + "<button class=" + "deleting" + " id = "+i+"> 刪除</button>"+ "</li>";
    }
    html_2="<ul>"+html+"</ul>";
    b.innerHTML=html_2;
  }
  btn.onclick = displaying_text;
</script>
<script>
$(document).ready(function() {
  //監聽表單提交事件
  $('#searchForm').submit(function(e) {
    e.preventDefault();  //防止表單提交刷新頁面
    
    //獲取輸入的姓名
    var name = $('#name').val();
    
    //使用 AJAX 發送 POST 請求
    $.ajax({
      type: 'POST',
      url: 'search.php',  //PHP 搜尋程式的路徑
      data: {name: name},  //傳遞要查詢的姓名
      success: function(response) {
        //解析文件內容並將其轉換為 HTML 表格
        var lines = response.split('、');
        var table = "<table id='bmr' border='1'>";
        table += "<tr bgcolor='#00008B'>";
        table += "<th><font color='yellow'>name</font></th>";
        table += "<th><font color='yellow'>gait</font></th>";
        table += "</tr>";
        //table += '<tr>';

        for (var i=0; i<lines.length-1; i++) {
          var cells = lines[i].split('、');
          if( i%2 ==0){
            table += '<tr>';
          }
          for (var j = 0; j < cells.length; j++) {
            table += '<td>' + cells[j] + '</td>';
          }
          if(i%2==1) {
            table += '</tr>';
          }     
        }
        //table += '</tr>';
        table += '</table>';
      
        //在結果區域顯示返回的結果
        //將 HTML 表格插入到頁面中
        $('#result').html(table);
      }
    });
  });
});
</script>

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
      if ($_SERVER["REQUEST_METHOD"]=="POST"){
        $name=$_POST['name'];
      
    //利用implode來接checkbox的資料

      // 準備 SQL 查詢語句
      $sql_1 = "SELECT * FROM `gait_1` WHERE `name` = '$name'";
      //$sql_1 = "SELECT * FROM `gait_1`";
      $result = $conn->query($sql_1);
      echo "<table  border='1'>";
      echo "<tr bgcolor='#00008B'>";
      echo "<th><font color='yellow'>name</font></th>";
      echo "<th><font color='yellow'>gait</font></th>";
      echo "</tr>";

      if($result!=NULL){
        while ($row = $result->fetch_assoc()) {
          echo "<tr align='center'>";
          echo "<td>".$row['name']."</td>";
          echo "<td>".$row['gait']."</td>";
          echo "</tr>";

          
      }}else{
        echo "<p>no data</p>";
      }
      echo "</table>";
          // 關閉資料庫連接
      $conn->close();}
      ?>

</div>

</body>
</html>

