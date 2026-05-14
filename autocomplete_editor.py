from PyQt5.QtWidgets import QTextEdit, QCompleter
from PyQt5.QtCore import Qt, QStringListModel
from PyQt5.QtGui import QTextCursor


class AutoCompleteTextEdit(QTextEdit):
    def __init__(self, words):
        super().__init__()

        self.model = QStringListModel()
        self.model.setStringList(words)

        self.completer = QCompleter(self.model, self)
        self.completer.setWidget(self)
        self.completer.setCaseSensitivity(Qt.CaseInsensitive)
        self.completer.setCompletionMode(QCompleter.PopupCompletion)

        self.completer.activated[str].connect(self.insert_completion)

    def insert_completion(self, completion):
        if not completion:
            return

        tc = self.textCursor()
        prefix = self.completer.completionPrefix()

        tc.select(QTextCursor.WordUnderCursor)
        tc.removeSelectedText()
        tc.insertText(completion)
        self.setTextCursor(tc)

    def text_under_cursor(self):
        tc = self.textCursor()
        tc.select(QTextCursor.WordUnderCursor)
        return tc.selectedText()

    def keyPressEvent(self, event):
        popup = self.completer.popup()

        if popup.isVisible() and event.key() in (Qt.Key_Return, Qt.Key_Enter):
            event.accept()
            index = popup.currentIndex()
            completion = index.data()
            self.insert_completion(completion)
            popup.hide()
            return

        if event.key() == Qt.Key_Tab:
            self.insertPlainText("    ")
            return

        super().keyPressEvent(event)

        prefix = self.text_under_cursor()
        if not prefix:
            popup.hide()
            return

        self.completer.setCompletionPrefix(prefix)
        self.completer.popup().setCurrentIndex(
            self.completer.completionModel().index(0, 0)
        )

        rect = self.cursorRect()
        rect.setWidth(self.completer.popup().sizeHintForColumn(0))
        self.completer.complete(rect)