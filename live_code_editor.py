import ctypes
import sys
import webbrowser

from ctypes import wintypes
from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QSplitter, QDialog
from PyQt5.QtCore import Qt
from PyQt5.QtWebEngineWidgets import QWebEngineView

from autocomplete_editor import AutoCompleteTextEdit
from code_highlighter import CodeHighlighter
from file_operations import save_html_file, load_file_content
from preview_generator import build_preview_html
from styles import EDITOR_STYLE, BUTTON_STYLE, APP_STYLE
from syntax import SYNTAX_LIST

DEVELOPER_NAME = "Nitai Suthar"
DEVELOPER_TEAM = "RUDRAM DEV"
APP_VERSION = "1.0.8"
Website_URL = "https://yourwebsite.com"


class HelpDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About")
        self.setFixedSize(420, 200)

        layout = QVBoxLayout(self)

        info_label = QLabel(
            f"<b>Developer:</b> {DEVELOPER_NAME}<br>"
            f"<b>DevTeam:</b> {DEVELOPER_TEAM}<br>"
            f"<b>Version:</b> {APP_VERSION}<br>"
            f"<b>Click [Learn More] to more info about me</b>"
        )
        info_label.setWordWrap(True)
        layout.addWidget(info_label)

        button_layout = QHBoxLayout()
        button_layout.addStretch()

        learn_more_btn = QPushButton("Learn More")
        close_btn = QPushButton("Close")

        learn_more_btn.clicked.connect(self.open_portfolio)
        close_btn.clicked.connect(self.accept)

        button_layout.addWidget(learn_more_btn)
        button_layout.addWidget(close_btn)
        layout.addLayout(button_layout)

    def open_portfolio(self):
        webbrowser.open(Website_URL)


class LiveCodeEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Codedit")
        self.setGeometry(100, 100, 1400, 800)
        self.init_ui()
        self._apply_native_titlebar_colors("#080e17", "#ffffff")

    def _apply_native_titlebar_colors(self, caption_hex, text_hex):
        if sys.platform != "win32":
            return

        try:
            hwnd = wintypes.HWND(int(self.winId()))
            dwmapi = ctypes.windll.dwmapi
            DWMWA_CAPTION_COLOR = 35
            DWMWA_TEXT_COLOR = 36

            def _hex_to_colorref(hex_color):
                rgb = int(hex_color.lstrip("#"), 16)
                red = rgb >> 16 & 0xFF
                green = rgb >> 8 & 0xFF
                blue = rgb & 0xFF
                return wintypes.DWORD(red | (green << 8) | (blue << 16))

            caption_color = _hex_to_colorref(caption_hex)
            text_color = _hex_to_colorref(text_hex)

            dwmapi.DwmSetWindowAttribute(hwnd, DWMWA_CAPTION_COLOR, ctypes.byref(caption_color), ctypes.sizeof(caption_color))
            dwmapi.DwmSetWindowAttribute(hwnd, DWMWA_TEXT_COLOR, ctypes.byref(text_color), ctypes.sizeof(text_color))
        except Exception:
            pass

    def init_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)

        main_layout = QVBoxLayout()
        main_widget.setLayout(main_layout)

        top_bar = QHBoxLayout()

        self.run_btn = QPushButton("Run")
        self.save_btn = QPushButton("Save")
        self.clear_btn = QPushButton("Clear")
        self.open_btn = QPushButton("Open")
        self.help_btn = QPushButton("Help")

        top_bar.addWidget(self.run_btn)
        top_bar.addWidget(self.save_btn)
        top_bar.addWidget(self.clear_btn)
        top_bar.addWidget(self.open_btn)
        top_bar.addWidget(self.help_btn)
        top_bar.addStretch()

        splitter = QSplitter(Qt.Horizontal)

        editor_widget = QWidget()
        editor_layout = QVBoxLayout()
        editor_widget.setLayout(editor_layout)

        self.html_editor = AutoCompleteTextEdit(SYNTAX_LIST)
        self.css_editor = AutoCompleteTextEdit(SYNTAX_LIST)
        self.js_editor = AutoCompleteTextEdit(SYNTAX_LIST)

        self.html_editor.setStyleSheet(EDITOR_STYLE)
        self.css_editor.setStyleSheet(EDITOR_STYLE)
        self.js_editor.setStyleSheet(EDITOR_STYLE)

        self.html_editor.setPlainText("<h1> Hello World</h1>"\
        "<h2>This app is built by Nitai Suthar (Sutradhar)</h2>")
        self.css_editor.setPlainText("body{background:#061633;color:white;}")
        self.js_editor.setPlainText("console.log('Hello JS');")

        editor_layout.addWidget(QLabel("HTML"))
        editor_layout.addWidget(self.html_editor)
        editor_layout.addWidget(QLabel("CSS"))
        editor_layout.addWidget(self.css_editor)
        editor_layout.addWidget(QLabel("JS"))
        editor_layout.addWidget(self.js_editor)

        self.html_highlighter = CodeHighlighter(self.html_editor.document())
        self.css_highlighter = CodeHighlighter(self.css_editor.document())
        self.js_highlighter = CodeHighlighter(self.js_editor.document())

        self.preview = QWebEngineView()

        splitter.addWidget(editor_widget)
        splitter.addWidget(self.preview)
        splitter.setSizes([700, 700])

        main_layout.addLayout(top_bar)
        main_layout.addWidget(splitter)

        for b in [self.run_btn, self.save_btn, self.clear_btn, self.open_btn, self.help_btn]:
            b.setStyleSheet(BUTTON_STYLE)

        self.setStyleSheet(APP_STYLE)

        self.run_btn.clicked.connect(self.update_preview)
        self.save_btn.clicked.connect(self.save_file)
        self.clear_btn.clicked.connect(self.clear_all)
        self.open_btn.clicked.connect(self.open_file)
        self.help_btn.clicked.connect(self.show_help)

        self.html_editor.textChanged.connect(self.update_preview)
        self.css_editor.textChanged.connect(self.update_preview)
        self.js_editor.textChanged.connect(self.update_preview)

        self.update_preview()

    def update_preview(self):
        html = self.html_editor.toPlainText()
        css = self.css_editor.toPlainText()
        js = self.js_editor.toPlainText()
        self.preview.setHtml(build_preview_html(html, css, js))

    def save_file(self):
        html = self.html_editor.toPlainText()
        css = self.css_editor.toPlainText()
        js = self.js_editor.toPlainText()
        save_html_file(self, html, css, js)

    def open_file(self):
        path, content = load_file_content(self)
        if not path:
            return

        if path.endswith(".css"):
            self.css_editor.setPlainText(content)
        elif path.endswith(".js"):
            self.js_editor.setPlainText(content)
        else:
            self.html_editor.setPlainText(content)

        self.update_preview()

    def clear_all(self):
        self.html_editor.clear()
        self.css_editor.clear()
        self.js_editor.clear()

    def show_help(self):
        dialog = HelpDialog(self)
        dialog.exec_()