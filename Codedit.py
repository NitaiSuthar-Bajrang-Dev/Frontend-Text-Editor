import sys
from PyQt5.QtWidgets import QApplication
from live_code_editor import LiveCodeEditor
from PyQt5.QtGui import QIcon


def main():
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("icon.jpg")) # icon here
    window = LiveCodeEditor()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()