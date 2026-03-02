# UI_Constants.py
# 定义深色工业风全局样式表

DARK_THEME_QSS = """
/* 全局背景与字体 */
QMainWindow, QWidget {
    background-color: #1A1B26; /* 深夜蓝背景 */
    color: #A9B1D6;           /* 柔和的科技灰/蓝字 */
    font-family: "Segoe UI", "Microsoft YaHei";
    font-size: 14px;
}

/* 标题标签 */
QLabel#TitleLabel {
    color: #7AA2F7;           /* 亮蓝色大标题 */
    font-size: 24px;
    font-weight: bold;
    padding: 10px;
}

QLabel#SubTitleLabel {
    color: #E0AF68;           /* 警告/强调色 */
    font-size: 16px;
    font-weight: bold;
}

/* 按钮样式 */
QPushButton {
    background-color: #24283B;
    border: 1px solid #414868;
    border-radius: 6px;
    color: #C0CAF5;
    padding: 8px 16px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #3D59A1; /* 鼠标悬浮高亮蓝 */
    border: 1px solid #7AA2F7;
    color: #FFFFFF;
}

QPushButton:pressed {
    background-color: #2AC3DE; /* 按下时的青色反馈 */
}

/* 输入框样式 */
QLineEdit {
    background-color: #1F2335;
    border: 1px solid #565F89;
    border-radius: 4px;
    padding: 4px 8px;
    color: #FFFFFF;
}

QLineEdit:focus {
    border: 1px solid #7AA2F7;
}

/* 文本展示区 */
QTextEdit {
    background-color: #15161E;
    border: 1px solid #292E42;
    border-radius: 6px;
    color: #9ECE6A;           /* 终端绿色输出字 */
    font-family: "Consolas", monospace;
}
"""