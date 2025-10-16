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
  <label for="name">請輸入要查詢的姓名：
    <input type="text" name="name" id="name" required="required">
  </label>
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


<div style="display : flex;">


<div style="width:60px;   border : 2px black solid; margin:auto;">
  <table>
    <tr>
      <th>
        a
      </th>
      <th>
        b
      </th>
      <th>
        c
      </th>
      <th>
        d
      </th>

    </tr>
    <tr>
      <td>
        1
      </td>
      <td>
        2
      </td>
      <td>
        3
      </td>
      <td>
        4
      </td>
    </tr>
    <tr>
      <td>
        2
      </td>
      <td>
        6
      </td>
      <td>
        7
      </td>
    </tr>
    <td>
      1
    </td>
  </table>
</div>

<div stlye="margin : auto;">
  <table>
    <tr>
    <th>
      ab
    </th>
    <th>
      bfo
    </th>
    <th>
      odfj
    </th>
    <th>
      dfl
    </th>
    </tr>
    <tr>
      <td>
        45
      </td>
      <td>
        66
      </td>
      <td>
        49
      </td>
      <td>
        64
      </td>
    </tr>

  </table>
</div>
</div>

</body>
</html>

