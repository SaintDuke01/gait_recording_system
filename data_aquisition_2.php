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

#icon {
  border: 8px solid #eee;
  border-top: 8px solid #04AA6D;
  border-radius: 50%;
  width: 48px;
  height: 48px;
  animation: spin 1s linear infinite;
  margin: 20px auto;
}
@keyframes spin {
  0% { transform: rotate(0deg);}
  100% { transform: rotate(360deg);}
}
</style>
</head>


<body>
<h2>統計員工 BMR 數據</h2>
<?php
  
//顯示主功能選單
include("menu_bar.html");
?>

<h3>上傳影片</h3>
<form id ="uploadForm" action="video_process_1.php" method="POST" enctype="multipart/form-data">
    <input type="file" name="video" accept="video/*" required>
    <button type="submit">上傳</button>
  </form>

  <div id="imageContainer"></div>
  <div id="analyzing_result">
    
  </div>

  <script>
    let videoPath = "";
    let outputPath = "";
    function print_info(){
      var html="";
      html+= "<p> 上傳中... </p>";
      html+= "<p> 請稍等 </p>";
      document.getElementById('imageContainer').innerHTML = html;
    }

    function print_info_2(videoPath,outputPath){
      var html="";
      html+= "<p> 分析中... </p>";
      html+= "<p> 請稍等 </p>";
      html+="影片路徑為"+  videoPath;
      html+="目標資料夾為"+  outputPath;
      html+="<div id=icon></div>";
      document.getElementById('analyzing_result').innerHTML = html;
    }

    function analyzing_2(videoPath,outputPath){
      document.getElementById('analyze').addEventListener('click', function (e) {
      const formData = new FormData();

      formData.append('inputPath', videoPath);
      formData.append('outputPath', outputPath);

      fetch('./video_process_2.php', {
        method: 'POST',
        body: formData
      })
      .then(res => res.json())
      .then(data => {
        const container = document.getElementById('analyzing_result');
        var html_1="";
        html_1+='<pre>' + JSON.stringify(data, null, 2) + '</pre>';

        container.innerHTML = html_1;
        
      })
      .catch(err => {
        console.error(err);
        console.log(formData[0])
        document.getElementById('analyzing_result').textContent = err+'錯誤：無法取得資料';
      });
      print_info_2(videoPath,outputPath);


    });}


    
    
  </script>
    
  <script>
    
    document.getElementById('uploadForm').addEventListener('submit', function (e) {
      e.preventDefault();

      

      const formData = new FormData(this);
      fetch('./video_process_1.php', {
        method: 'POST',
        body: formData
      })
      .then(res => res.json())
      .then(data => {
        console.log(data.path);
        console.log(data.outputPath);
        videoPath=data.path;
        outputPath=data.outputPath;
        const container = document.getElementById('imageContainer');
        var html_1="";
        html_1+='<pre>' + JSON.stringify(data, null, 2) + '</pre>';
        html_1+="<button id=analyze onclick=analyzing_2(videoPath,outputPath) style=width:100px;background-color:green;color:white>開始分析</button>";
        html_1+="";
        container.innerHTML = html_1;
      })
      .catch(err => {
        console.error(err);
        document.getElementById('imageContainer').textContent = '錯誤：無法取得資料';
      });

       print_info();


    });

   

  </script>

    <script>

   

  </script>
  <form action="video_process_2.php">
    <button type="submit"> 提交</button>
  </form>

</body>
</html>
