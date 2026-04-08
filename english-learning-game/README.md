# 英语学习小游戏 (English Learning Game)

一个基于 FastAPI + Vue.js 的英语学习网站，适合小学 1-6 年级学生使用。

## 功能特点

- 🎨 **色彩鲜艳**：每个年级都有独特的渐变色彩主题
- 🔊 **正确发音**：使用浏览器原生语音合成 API，提供标准英语发音
- 📚 **分级学习**：从一年级到六年级，难度逐步提升
- 🎮 **游戏化学习**：包含学习模式和测验模式
- 🏆 **积分系统**：答题获得积分，激励学习

## 技术栈

### 后端
- FastAPI (Python Web 框架)
- Uvicorn (ASGI 服务器)
- Pydantic (数据验证)

### 前端
- Vue.js 3 (渐进式 JavaScript 框架)
- 原生 CSS3 (动画和样式)
- Web Speech API (语音合成)

## 项目结构

```
english-learning-game/
├── backend/
│   ├── main.py              # FastAPI 后端主程序
│   └── requirements.txt     # Python 依赖
└── frontend/
    ├── index.html           # 主页面
    ├── style.css            # 样式文件
    └── app.js               # Vue.js 应用逻辑
```

## 安装与运行

### 1. 启动后端服务

```bash
cd backend
pip install -r requirements.txt
python main.py
```

后端服务将在 http://localhost:8000 运行

### 2. 打开前端页面

直接在浏览器中打开 `frontend/index.html` 文件，或者使用本地服务器：

```bash
cd frontend
python -m http.server 8080
```

然后在浏览器中访问 http://localhost:8080

## 使用说明

1. **选择年级**：从 1-6 年级中选择适合的级别
2. **学习模式**：
   - 查看单词卡片，包含英文单词、中文翻译、例句和表情符号
   - 点击"发音"按钮或单词卡片听取标准英语发音
3. **测验模式**：
   - 根据中文意思选择正确的英文单词
   - 答对获得 10 分，答错可以重试
   - 实时显示得分、正确和错误次数

## 词汇表

每个年级包含 10 个单词，共 60 个单词：

- **一年级**：基础日常词汇 (apple, book, cat, dog, etc.)
- **二年级**：常见名词和动词 (animal, banana, color, doctor, etc.)
- **三年级**：形容词和稍复杂词汇 (beautiful, computer, delicious, etc.)
- **四年级**：中级词汇 (adventure, butterfly, challenge, etc.)
- **五年级**：高级抽象词汇 (achievement, brilliant, communication, etc.)
- **六年级**：复杂词汇 (accomplishment, beneficial, contribution, etc.)

## API 接口

- `GET /api/words/{grade}` - 获取指定年级的单词列表
- `GET /api/quiz/{grade}` - 获取指定年级的测验题目
- `GET /api/all-grades` - 获取所有年级信息

## 浏览器兼容性

- Chrome (推荐)
- Firefox
- Safari
- Edge

需要支持以下特性：
- ES6+ JavaScript
- Web Speech API (用于发音)
- CSS3 动画

## 开发说明

### 添加新单词

在 `backend/main.py` 中的 `vocabulary_data` 字典中添加新的单词条目：

```python
{
    "word": "example",
    "translation": "例子",
    "example": "This is an example.",
    "emoji": "📝"
}
```

### 自定义样式

修改 `frontend/style.css` 来调整颜色、动画和布局。

## 许可证

MIT License
