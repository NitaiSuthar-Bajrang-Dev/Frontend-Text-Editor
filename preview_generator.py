def build_preview_html(html: str, css: str, js: str) -> str:
    return f"""
<!DOCTYPE html>
<html>
<head>
<style>
{css}
</style>
</head>

<body>
{html}

<script>
{js}
</script>

</body>
</html>
"""