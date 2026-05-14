import re
from PyQt5.QtGui import QSyntaxHighlighter, QTextCharFormat, QColor, QFont


class CodeHighlighter(QSyntaxHighlighter):
    def __init__(self, document):
        super().__init__(document)

        self.rules = []

        self.tag_color = QColor("#00ffff")
        self.attr_color = QColor("#ffcc00")
        self.string_color = QColor("#00ff88")
        self.keyword_color = QColor("#c678dd")
        self.number_color = QColor("#61afef")

        tag_format = QTextCharFormat()
        tag_format.setForeground(self.tag_color)
        self.rules.append((re.compile(r"</?\b[a-zA-Z0-9]+"), tag_format))

        attr_format = QTextCharFormat()
        attr_format.setForeground(self.attr_color)
        self.rules.append((re.compile(r"\b[a-zA-Z-:]+\s*="), attr_format))

        string_format = QTextCharFormat()
        string_format.setForeground(self.string_color)
        self.rules.append((re.compile(r'".*?"|\'.*?\''), string_format))

        keyword_format = QTextCharFormat()
        keyword_format.setForeground(self.keyword_color)
        keyword_format.setFontWeight(QFont.Bold)

        keywords = [
            "function", "return", "const", "let", "var",
            "if", "else", "for", "while", "class", "new"
        ]

        for kw in keywords:
            self.rules.append((re.compile(rf"\b{kw}\b"), keyword_format))

        number_format = QTextCharFormat()
        number_format.setForeground(self.number_color)
        self.rules.append((re.compile(r"\b\d+\b"), number_format))

    def highlightBlock(self, text):
        for pattern, fmt in self.rules:
            for match in pattern.finditer(text):
                start = match.start()
                length = match.end() - match.start()
                self.setFormat(start, length, fmt)