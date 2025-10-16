-- 資料庫： healthcare
-- --------------------------------------------------------
-- 資料表結構 bwh
CREATE TABLE bwh (
  id int(11) NOT NULL AUTO_INCREMENT,
  stno char(9) NOT NULL,
  measure_date date NOT NULL DEFAULT CURRENT_TIMESTAMP,
  height float NOT NULL,
  weight float NOT NULL,
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- 傾印資料表的資料 bwh
INSERT INTO bwh (stno, height, weight) VALUES
('109741258', 168.0, 68.0),
('110001753', 171.5, 75.0),
('110001754', 165.5, 60.5),
('110002751', 166.0, 57.0),
('110003005', 165.5, 51.5),
('110003010', 169.0, 67.5),
('110004012', 180.0, 88.5),
('110456789', 175.0, 70.5),
('111456951', 165.5, 58.0),
('123456789', 180.0, 75.0),
('110003025', 167.5, 55.5),
('111003159', 180.5, 80.5),
('109741258', 168.0, 68.5),
('110001753', 171.5, 75.5),
('110001754', 165.5, 60.0),
('110002751', 166.0, 57.5),
('110003005', 165.5, 51.0),
('110003010', 169.0, 67.0),
('110004012', 180.0, 88.0),
('110456789', 175.0, 70.0),
('111456951', 165.5, 58.5),
('123456789', 180.0, 75.5),
('110003025', 167.5, 55.0),
('111003159', 180.5, 80.0);

-- --------------------------------------------------------
-- 資料表結構 department
CREATE TABLE department (
  dept_id char(3) NOT NULL,
  dept_title varchar(15) NOT NULL,
  PRIMARY KEY (dept_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- 傾印資料表的資料 department
INSERT INTO department (dept_id, dept_title) VALUES
('D01', '醫務管理暨醫療資訊學系'),
('D02', '醫學檢驗生物技術學系'),
('D03', '公共衛生學系'),
('D04', '物理治療學系'),
('D05', '職能治療學系'),
('D06', '醫學影像暨放射科學系');

-- --------------------------------------------------------
-- 資料表結構 student
CREATE TABLE student (
  stno char(9) NOT NULL,
  stname varchar(10) NOT NULL,
  gender char(1) NOT NULL,
  department char(3) NOT NULL,
  birthday date NOT NULL,
  height float NOT NULL,
  weight float NOT NULL,
  PRIMARY KEY (stno)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- 傾印資料表的資料 student
INSERT INTO student (stno, stname, gender, department, birthday, height, weight) VALUES
('109741258', '孫彼得', 'M', 'D01', '2001-03-08', 168.0, 68.0),
('110001753', '周觀光', 'M', 'D02', '2006-05-06', 171.5, 75.0),
('110001754', '吳正光', 'M', 'D03', '2006-05-04', 165.5, 60.5),
('110002751', '林佳媛', 'F', 'D04', '2007-01-02', 166.0, 57.0),
('110003005', '蔡舒舒', 'F', 'D01', '2007-05-02', 165.5, 51.5),
('110003010', '路嘉義', 'M', 'D02', '2005-05-05', 169.0, 67.5),
('110004012', '金晨光', 'M', 'D02', '2000-01-30', 180.0, 88.5),
('110456789', '錢曉華', 'M', 'D05', '2005-02-05', 175.0, 70.5),
('111456951', '李嘉芳', 'F', 'D06', '2006-01-01', 165.5, 58.0),
('123456789', '趙大華', 'M', 'D01', '2000-05-02', 180.0, 75.0),
('110003025', '何雪萍', 'F', 'D03', '2025-06-07', 167.5, 55.5),
('111003159', '江永慶', 'M', 'D04', '2004-03-05', 180.5, 80.5);

-- --------------------------------------------------------
-- 資料表結構 tutee
CREATE TABLE tutee (
  stno char(9) NOT NULL,
  stname varchar(10) NOT NULL,
  gender char(1) NOT NULL,
  department char(3) NOT NULL,
  birthday date NOT NULL,
  PRIMARY KEY (stno)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- 傾印資料表的資料 tutee
INSERT INTO tutee (stno, stname, gender, department, birthday) VALUES
('109741258', '孫彼得', 'M', 'D01', '2001-03-08'),
('110001753', '周觀光', 'M', 'D02', '2006-05-06'),
('110001754', '吳正光', 'M', 'D03', '2006-05-04'),
('110002751', '林佳媛', 'F', 'D04', '2007-01-02'),
('110003005', '蔡舒舒', 'F', 'D01', '2007-05-02'),
('110003010', '路嘉義', 'M', 'D02', '2005-05-05'),
('110004012', '金晨光', 'M', 'D02', '2000-01-30'),
('110456789', '錢曉華', 'M', 'D05', '2005-02-05'),
('111456951', '李嘉芳', 'F', 'D06', '2006-01-01'),
('123456789', '趙大華', 'M', 'D01', '2000-05-02'),
('110003025', '何雪萍', 'F', 'D03', '2025-06-07'),
('111003159', '江永慶', 'M', 'D04', '2004-03-05');

-- --------------------------------------------------------
-- 資料表結構 user_account
CREATE TABLE user_account (
  account varchar(10) NOT NULL,
  password char(60) NOT NULL,
  name varchar(10) NOT NULL,
  phone char(10) NOT NULL,
  PRIMARY KEY (account)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

-- 傾印資料表的資料 user_account
INSERT INTO user_account (account, password, name, phone) VALUES
('Lucas', '$2y$10$252NV80D1uFd9Lmt9Rv2JOXBw/WeZAcMXePEMZ/aZiECldelZUgHK', '陸卡詩', '0911258963'),
('Peter', '$2y$10$/WnwIuHrs9EGCqlQwCUItOSizC3MnCmadRetwHtAPvThAfgUSqOH6', '林彼得', '0910456789');

