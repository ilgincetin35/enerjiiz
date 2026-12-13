"""Swagger belgesinin metinleri ve kurumsal görünümü."""

from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import HTMLResponse

DESCRIPTION = """
Elektrik, su ve doğalgaz faturalarını toplar, olağandışı tüketimi tespit eder ve benzer binaları kıyaslar.

**Nasıl kullanılır?** Sağ üstteki **Authorize** düğmesine basın, `username` alanına e-posta adresinizi,
`password` alanına parolanızı yazın.

| Rol | Yetki |
|---|---|
| `ADMIN` | Bina, sayaç, fatura ve kullanıcı yönetimi |
| `ENGINEER` | Faturaları görüntüleme, anomalileri inceleme ve kapatma |
| `EXECUTIVE` | Göstergeleri ve anomali özetini görüntüleme |

Fatura dönemleri `YYYY-MM` biçimindedir. Hatalar `{"detail": "Türkçe açıklama"}` olarak döner.
"""

TAGS = [
    {"name": "Kimlik doğrulama", "description": "Giriş ve oturum bilgisi"},
    {"name": "Kullanıcılar", "description": "Kullanıcı yönetimi (yalnızca ADMIN)"},
    {"name": "Binalar", "description": "Bina kayıtları ve verimlilik puanları"},
    {"name": "Sayaçlar", "description": "Binalara bağlı elektrik, su ve doğalgaz sayaçları"},
    {"name": "Faturalar", "description": "Tekil ve toplu fatura girişi, fatura listesi"},
    {"name": "Anomaliler", "description": "Tüketim uyarıları ve müdahale kayıtları"},
    {"name": "Göstergeler", "description": "Dashboard için toplam ve kırılımlar"},
]

# Yetki gerektiren router'ların ortak hata yanıtları
AUTH_RESPONSES = {
    401: {"description": "Oturum yok veya süresi dolmuş"},
    403: {"description": "Rolün bu işlem için yetkisi yok"},
}

_STYLE = """
<style>
  body { margin: 0; background: #f5f7f7; }
  .brand { background: #0c3c3e; padding: 16px 0; }
  .brand div { max-width: 1460px; margin: 0 auto; padding: 0 20px; display: flex; align-items: center; justify-content: space-between; }
  .brand img { height: 52px; display: block; }
  .brand a { color: #fff; font: 600 14px Inter, system-ui, sans-serif; }
  .swagger-ui, .swagger-ui .info .title, .swagger-ui .opblock-tag, .swagger-ui .btn,
  .swagger-ui .opblock .opblock-summary-description { font-family: Inter, system-ui, sans-serif; }
  .swagger-ui .info { margin: 32px 0 20px; }
  .swagger-ui .info .title { color: #14292b; }
  .swagger-ui .scheme-container { background: transparent; box-shadow: none; padding: 0 0 12px; }
  .swagger-ui .btn.authorize { color: #0c3c3e; border-color: #0c3c3e; }
  .swagger-ui .btn.authorize svg { fill: #0c3c3e; }
  .swagger-ui .btn.execute { background: #0c3c3e; border-color: #0c3c3e; }
  .swagger-ui .opblock { box-shadow: none; border-radius: 8px; }
</style>
"""
_HEADER = (
    '<header class="brand"><div><img src="/assets/logo-dark.png" alt="Enerjiİz">'
    '<a href="/">Uygulamaya git</a></div></header>'
)


def register_docs(app: FastAPI) -> None:
    @app.get("/docs", include_in_schema=False)
    def swagger_ui() -> HTMLResponse:
        page = get_swagger_ui_html(
            openapi_url=app.openapi_url,
            title="Enerjiİz API Belgesi",
            swagger_favicon_url="/assets/logo-icon.png",
            swagger_ui_parameters={
                "docExpansion": "list",
                "defaultModelsExpandDepth": -1,
                "persistAuthorization": True,
                "displayRequestDuration": True,
                "filter": True,
            },
        )
        html = page.body.decode("utf-8")
        html = html.replace("</head>", _STYLE + "</head>", 1).replace("<body>", "<body>" + _HEADER, 1)
        return HTMLResponse(html)
