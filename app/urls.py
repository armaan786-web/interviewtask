from rest_framework.routers import DefaultRouter
from django.urls import path,include

from . import views
router = DefaultRouter()
router.register(r'items', views.EmergencyContactViewSet, basename='items')

urlpatterns = router.urls


urlpatterns = [
    path('', views.contact_list, name='contact_list'),

    path('add/', views.add_contact, name='add_contact'),
    path('edit/<int:id>/', views.edit_contact, name='edit_contact'),
    path('delete/<int:id>/', views.delete_contact, name='delete_contact'),
    path('api/', include(router.urls)),
]
