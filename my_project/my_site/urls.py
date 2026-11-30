from django.urls import path

from my_site.views import ApiProductView

urlpatterns = [
    path('product/', ApiProductView.as_view(), name='product'),
    path('product/<int:id>/', ApiProductView.as_view()),
]
