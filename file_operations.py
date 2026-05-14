from PyQt5.QtWidgets import QFileDialog, QMessageBox
from preview_generator import build_preview_html


def save_html_file(parent, html: str, css: str, js: str):
    path, _ = QFileDialog.getSaveFileName(
        parent, "Save File", "", "HTML Files (*.html)"
    )

    if not path:
        return

    final_html = build_preview_html(html, css, js)

    with open(path, "w", encoding="utf-8") as f:
        f.write(final_html)

    QMessageBox.information(parent, "Saved", "File saved successfully!")


def load_file_content(parent):
    path, _ = QFileDialog.getOpenFileName(
        parent,
        "Open File",
        "",
        "Web Files (*.html *.css *.js *.txt)"
    )

    if not path:
        return None, None

    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        return path, content
    except Exception as e:
        QMessageBox.critical(parent, "Error", str(e))
        return None, None