<html>
<head>
  <meta http-equiv="content-type" content="text/html; charset=utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Employee Search</title>
  <link rel="stylesheet" href="./css/mystyle.css">
  <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js"></script>
</head>

<body>
<h2>查詢員工資料 (使用 AJAX 技術)</h2>
<?php
  //顯示主功能選單
  include("menu_bar.html");
?>
<br><br>

<form id="searchForm">
  <label for="name">選擇員工:</label>
  <select id="name" name="name">
    <?php
    //開啟 employee.txt 文件
    $file = fopen("employee.txt", "r");

    //初始化一個空的名字陣列
    $names = array();
    //讀取文件，將名字存入 $names 陣列
    while (!feof($file)) {
        $line = fgets($file);
        $data = explode(",", $line);
        if (isset($data[1])) {
            $name = trim($data[2]);  //移除名字兩側的空格
            if (!empty($name)) {
                $names[] = $name;
            }
        }
    }

    //關閉文件
    fclose($file);

    //將名字選項加入到下拉選單中
    foreach ($names as $name) {
        echo "<option value='$name'>$name</option>";
    }
    ?>
  </select>
  <button type="submit"> 查詢資料 </button>
</form>
<div id="result"></div>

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
        table += "<th><font color='yellow'>登入日期</font></th>";
        table += "<th><font color='yellow'>學號</font></th>";    
        table += "<th><font color='yellow'>姓名</font></th>";
        table += "<th><font color='yellow'>性別</font></th>";        
        table += "<th><font color='yellow'>年級</font></th>";
        table += "<th><font color='yellow'>生日</font></th>";         
        table += "<th><font color='yellow'>系別</font></th>";
        table += "<th><font color='yellow'>社團</font></th>";        
        table += "<th><font color='yellow'>身高</font></th>";
        table += "<th><font color='yellow'>體重</font></th>";
        table += "</tr>";
        table += "<tr align='center'>";
        for (var i=0; i<lines.length; i++) {
          var cells = lines[i].split('、');
          //table += '<tr>';
          for (var j = 0; j < cells.length; j++) {
            table += '<td>' + cells[j] + '</td>';
          }
          //table += '</tr>';
        }
        table += '</tr>';
        table += '</table>';
      
        //在結果區域顯示返回的結果
        //將 HTML 表格插入到頁面中
        $('#result').html(table);
      }
    });
  });
});
</script>
</body>
</html>

