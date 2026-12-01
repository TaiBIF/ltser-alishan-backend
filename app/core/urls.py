from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, re_path, include
from django.views.decorators.clickjacking import xframe_options_exempt
from django.views.static import serve
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions

schema_view = get_schema_view(
    openapi.Info(
        title="API",
        default_version="v1",
        description="Project API documentation",
    ),
    public=False,
    permission_classes=(permissions.IsAuthenticated,),
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("api.urls")),  # 觀測資料
    path("account/", include("account.urls")),  # 使用者資料
    path("account/auth/", include("account.auth_urls")),  # JWT
    path("dashboard/", include("dashboard.urls")),  # 後台資料
    # Swagger / ReDoc
    re_path(
        r"^swagger(?P<format>\.json|\.yaml)$",
        schema_view.without_ui(cache_timeout=0),
        name="schema-json",
    ),
    path(
        "swagger/",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
]


if settings.DEBUG:
    # Public report: allow the frontend on another origin to embed it in dev.
    # Production serves this file directly through Nginx.
    urlpatterns += [
        path(
            "media/2025-annual-report.pdf",
            xframe_options_exempt(serve),
            {
                "path": "2025-annual-report.pdf",
                "document_root": settings.MEDIA_ROOT,
            },
            name="annual-report-preview",
        ),
    ]
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
