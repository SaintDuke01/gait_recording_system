const express = require('express');
const cors = require('cors'); // 記得要 npm install cors
const app = express();

app.use(cors()); // 開啟跨網域通行證
app.use(express.json()); // 讓你拿得到 req.body

app.post('/api/data', (req, res) => {
    console.log(req.body);
    res.json({ message: "成功跨 Port 傳輸！" });
});

app.listen(3000);