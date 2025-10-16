<html>
<head>
  <meta http-equiv="content-type" content="text/html; charset=utf-8">
  <title>計算 BMI 的 PHP 程式</title>
</head>
  
<body>
<?php //PHP程式起始區域
  //自訂函數：判斷BMI值的評定結果
  function getBMIStatus($bmiValue) {
    if ($bmiValue > 35) {
      $status = "<font color=#ff0000>（重度肥胖）</font>";
    } elseif ($bmiValue > 30) {
      $status = "<font color=#ff0000>（中度肥胖）</font>";
    } elseif ($bmiValue > 27) {
      $status = "<font color=#ff0000>（輕度肥胖）</font>";
    } elseif ($bmiValue > 24) {
      $status = "<font color=#ff0000>（體重過重）</font>";
    } elseif ($bmiValue >= 18.5) {
      $status = "<font color=#0000ff>（體重標準）</font>";                    
    } else {
      $status = "<font color=#00ff00>（體重太輕）</font>";
    }
    return $status;
  }

  //自訂函數：依據性別判斷稱謂
  function getTitle($genderValue) {
    if ($genderValue == "M") {
      $title = "先生";
    } else {
      $title = "小姐";
    }
    return $title;
  }
  
  //自訂函數：依據生日計算年齡
  function getAge($dob) {
    // Set the birthday as a string in the format "YYYY-MM-DD"
    $birthday = $dob;

    // Calculate the age
    $age = date_diff(date_create($birthday), date_create('today'))->y;
    return $age;
  }  

  //post內的欄位名稱為input的name屬性

  //接收自己的是$_SERVER['PHP_SELF']
  //接收別人的是&_SERVER['REQUEST_METHOD']

  if ($_SERVER['REQUEST_METHOD'] == 'GET') {    
    $receive_mtehod = "* 資料接收方式：GET";
    $stNo = $_GET['stNo'];
    $stName = $_GET['stName'];
    $gender = $_GET['gender'];
    $grade = $_GET['grade'];
    //指定變數$birthday，接收form 傳來的生日資料(年/月/日)
    $birthday = $_GET["dob_year"]."/".$_GET["dob_month"]."/".$_GET["dob_day"];    
    $department = $_GET['department'];    
    $club = $_GET['club'];
    //指定變數$height，接收form 傳來的身高
    $height = $_GET['height'];
    //指定變數$weight，接收form 傳來的體重
    $weight = $_GET['weight'];      
  } else if ($_SERVER['REQUEST_METHOD'] == 'POST') {  
    $receive_mtehod = "* 資料接收方式：POST";
    $stNo = $_POST['stNo'];
    $stName = $_POST['stName'];
    $gender = $_POST['gender'];
    $grade = $_POST['grade'];
    //指定變數$birthday，接收form 傳來的生日資料(年/月/日)
    $birthday = $_POST["dob_year"]."/".$_POST["dob_month"]."/".$_POST["dob_day"];     
    $department = $_POST['department'];    
    $club = $_POST['club'];
    //指定變數$height，接收form 傳來的身高
    $height = $_POST['height'];
    //指定變數$weight，接收form 傳來的體重
    $weight = $_POST['weight'];
  }

  /* 組合字串
  implode()：把數個陣列的值組合成一個字串
  使用方法：implode($glue, $pieces)
  $glue：設置數組陣列值之間放置的內容，預設是空字串
  $pieces：要結合為字串的陣列的值
  */    
  //將複選的變數$club項目以"/"符號分割
  $myclub = implode("/", $club); 
  
  //檢查接收資料是否為空值
  if (empty($stNo)||empty($height)||empty($weight)) {
      echo "* Server：編號、身高或體重是空值，請輸入資料！";
      echo "<a href='form3.html'>《返回表單》</a>";
  } else {    
      //pow()函數：可以將數值計算至指定的次方數
      $bmi = $weight/pow($height/100, 2);
      //round()函數：可以將數值計算至指定的小數位數
      $bmi = round($bmi, 1);
      echo "<h2>PHP 程式：計算身體質量指數 BMI</h2>";
      //顯示主功能選單
      include("menu_bar.html");
      echo "<br><br>";
           
      echo "<font color='red'><b>$receive_mtehod</b></font>";
      echo "<br>";
      echo "* 學號：$stNo";
      echo "<br>";
      echo "* 姓名：$stName";
      echo "<br>";
      echo "* 生理性別：$gender";
      echo "<br>";
      echo "* 年級：$grade 年級";
      echo "<br>";
      echo "* 生日：".$birthday; //顯示生日
      echo "<br>";            
      echo "* 年齡：".getAge($birthday)." 歲";
      echo "<br>";
      echo "* 系別：$department";
      echo "<br>";
      echo "* 社團：$myclub";
      echo "<br>";      
      echo "* 身高：$height 公分";
      echo "<br>";
      echo "* 體重：$weight 公斤";
      echo "<br><br>";
      echo "* $stName ".getTitle($gender)." 好！您的 BMI = ".round($bmi, 1);
      echo getBMIStatus($bmi); 
      
      //將登錄資料存入文字檔案 employee.txt
      if (!$fp=fopen("employee.txt", "a")) { //檢查能否開啟資料輸入檔案 employee.txt
        echo "檔案無法開啟"; //如果不能開啟 employee.txt，則顯示檔案無法開啟
        exit;  //結束
      }
      
      //設定時區
      date_default_timezone_set("Asia/Taipei");
      //擷取local的系統時間
      $today = getdate();
      //時間格式 年/月/日-時:分
      $date = "$today[year]/$today[mon]/$today[mday]-$today[hours]:$today[minutes]";
      //寫入class.txt的時間格式
      $record1 = "$date,$stNo,$stName,$gender,$grade,$birthday,";
      $record2 = "$department,$myclub,$height,$weight\r\n";
      fputs($fp,$record1.$record2); //寫入輸入檔案class.txt
      fclose($fp);  //關閉檔案
    } 
  //PHP程式結束
?>

<div>
  <table>
    <tr>
    <th>
      name
    </th>
    <th>
      h_yscale
    </th>
    <th>
      file_path
    </th>
    </tr>
    <tr>
      <td>
        <?php 
        if ($_SERVER["METHOD_POST"=="post"]){
          $hostname=
          $password=
          $

          
        }
        ?>
      </td>
    </tr>
  </table>
</div>
</body>
</html>
