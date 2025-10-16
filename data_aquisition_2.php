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
<h2>統計員工 BMR 數據</h2>
<?php
  
//顯示主功能選單
include("menu_bar.html");
?>

<h3>上傳影片</h3>
<form id ="uploadForm" action="" method="POST" enctype="multipart/form-data">
    <input type="file" name="video" accept="video/*" required>
    <button type="submit">上傳</button>
  </form>

  <div id="imageContainer"></div>
  
  <script>
document.getElementById('uploadForm').addEventListener('submit', function (e) {
  e.preventDefault();

  const formData = new FormData(this);
  fetch('video_process.php', {
    method: 'POST',
    body: formData
  })
  .then(res => res.json())
  .then(data => {
    const container = document.getElementById('imageContainer');
    container.innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
  })
  .catch(err => {
    console.error(err);
    document.getElementById('imageContainer').textContent = '錯誤：無法取得資料';
  });
});
</script>

</body>
</html>
