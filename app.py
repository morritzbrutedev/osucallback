from flask import Flask, request

app = Flask(__name__)


@app.get("/")
def index():
    return (
        "<h2>osu! OAuth Callback</h2>"
        "<p>Abra <code>/osu/callback</code> pelo fluxo de login do osu!.</p>"
    )


@app.get("/osu/callback")
def osu_callback():
    code = request.args.get("code")
    state = request.args.get("state")
    error = request.args.get("error")

    if error:
        return f"<h2>Erro</h2><pre>{error}</pre>", 400

    if not code:
        return "<h2>Sem code</h2><p>Nenhum <code>code</code> recebido.</p>", 400

    html = """
    <h2>Sucesso</h2>
    <p>Copie o <b>code</b> abaixo e cole no Discord:</p>
    <pre style=\"padding:12px;background:#111;color:#eee;border-radius:8px;overflow:auto\">{code}</pre>
    <p>Comando:</p>
    <pre style=\"padding:12px;background:#111;color:#eee;border-radius:8px;overflow:auto\">!osu code {code}</pre>
    """.format(code=code)

    if state:
        html += (
            "<p><b>state</b> (opcional):</p>"
            f"<pre style=\"padding:12px;background:#111;color:#eee;border-radius:8px;overflow:auto\">{state}</pre>"
        )

    return html


if __name__ == "__main__":
    import os

    port = int(os.environ.get("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)
