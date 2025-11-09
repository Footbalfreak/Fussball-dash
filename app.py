from dash import Dash, html

app = Dash(__name__)
app.layout = html.Div([
    html.H1("⚽ Mein erstes Dashboard auf Render!"),
    html.P("Wenn du das hier online siehst, hat alles geklappt 🎉")
])

if __name__ == "__main__":
    app.run_server(host="0.0.0.0", port=8080, debug=True)
