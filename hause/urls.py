from django.urls import path
from . import views

# Sizning app nomingiz 'hause' bo'lgani uchun:
app_name = 'hause'

urlpatterns = [
    path('', views.ListView.as_view(), name='house_list'),
    path('detail/<int:pk>/', views.DetailsView.as_view(), name='detail'),
    path('create/',views.CreateView.as_view(),name='create'),
    path('update/<int:pk>',views.UpdateView.as_view(),name='update'),
    path('delete/<int:pk>',views.DeleteView.as_view(),name='delete')

]