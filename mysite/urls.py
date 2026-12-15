from django.contrib import admin
from django.urls import include, path
from mysite.views import HelloView

urlpatterns = [
    path("polls/", include("polls.urls")),
    path("admin/", admin.site.urls),
    path("api/hello/", HelloView.as_view(), name="hello"),
]
