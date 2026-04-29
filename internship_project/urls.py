from django.contrib import admin
from django.urls import path
from core.views import (
    index, login, signup, dashboard, forgot,
    editor, debug, community, profile,
    admin_panel, user_logout
)

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', index),
    path('login/', login),
    path('signup/', signup),
    path('dashboard/', dashboard),
    path('forgot/', forgot),
    path('editor/', editor),
    path('debug/', debug),
    path('community/', community),
    path('profile/', profile),
    path('admin-panel/', admin_panel),
    path('logout/', user_logout),
]