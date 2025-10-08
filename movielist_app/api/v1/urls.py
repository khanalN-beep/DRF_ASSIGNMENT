from django.urls import path

from movielist_app.api.v1 import views
from movielist_app.api.v1.views import StreamPlatformView, ReviewViewAV, ReviewDetailAV
from movielist_app.models import Review

urlpatterns = [
    path('list/', views.MovieListAV.as_view(), name='movies_list'),
    path('<int:pk>/', views.MovieDetailAV.as_view(), name='movie_details'),
    path('platform/', StreamPlatformView.as_view(), name='stream_platform'),
    path('platform/<int:pk>/', StreamPlatformView.as_view(), name='streamplatform-detail'),
    path('review/', ReviewViewAV.as_view(), name='review'),
    path('review/<int:pk>/', ReviewDetailAV.as_view(), name='review-detail'),
]
