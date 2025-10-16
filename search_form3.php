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
<div class="note" style="width:100%; background-color:yellow; border: black solid 2px; display:flex; flex-wrap:wrap; justify-content:center ">
  <div class="nav_title" style="width:100%; display:flex; justify-content:center">
    <p style="font-size:30px; ">my_worling_system</p></div>
  <div class="nav" style="border: black solid 2px; width:20%">
    <ul>
      <li><a href="#">代辦事項</a></li>
      <li><a href="#">流程順序</a></li>
      <li><a href="#">時程安排</a></li>
      <li><a href="#">自動框架</a></li>
      <li><a href="#">每日必做</a></li>
    </ul>
  </div>
  <div class="process" style=" width:75%; border:black solid 2px; padding: 5px; margin: 0 0 0 5px">
    <div class="input_area">
      <p class="label_for_date">
        輸入日期
      </p>
      <input type="date" name="subject_date" class="subject_date" >
      <p class="label_for_time">
        輸入時間
      </p>
      <input type="time" name="subject_time" class="subject_time" >
      <p class="label_for_subject">
        輸入事項
      </p>
      <input type="text" name="subject" class="subject" style="">
      <br>
      <button type="submit" class="smt_btn"> submit</button>
    </div>
    <div class="display_area">
      <script>
  
        var btn=document.getElementsByClassName("smt_btn")[0];

        var restoring_list=[];

        function display(){
          var sbj_time=document.getElementsByClassName("subject_time")[0].value;
          var sbj_date=document.getElementsByClassName("subject_date")[0].value;
          var subject= document.getElementsByClassName("subject")[0].value;
          var restoring_obj={"date":sbj_date,"time":sbj_time, "subject":subject}
          restoring_list.push(restoring_obj)
          var html="";

          html+=restoring_obj.date+restoring_obj.time+restoring_obj.subject;
          html+="<button id="+restoring_obj.date+restoring_obj.time+restoring_obj.subject+">"+"button</button>";
          html+="<br>";
          var id="";
          id=restoring_obj.date+restoring_obj.time+restoring_obj.subject;
          var deleting_btn = document.getElementById(id);
          document.getElementsByClassName("display_area")[0].innerHTML+=html;
          console.log(id)
        }

        btn.onclick=display;

      </script>

    </div>
  </div>
</div>
</body>
</html>

