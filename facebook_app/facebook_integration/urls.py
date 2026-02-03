# urls.py
from django.urls import path
from .views import (
    PostMessageView, PostPhotoView, PostReelView, 
    PostStoryView, CommentView, PostContentAPIView, InsightsView
)
from .views import (
    InstagramUserMediaView, InstagramUserInsightsView, InstagramMediaInsightsView, PostInstagramImageView
)

urlpatterns = [
    path('api/post_message/', PostMessageView.as_view(), name='post_message'),
    path('api/post_photo/', PostPhotoView.as_view(), name='post_photo'),
    path('api/post_reel/', PostReelView.as_view(), name='post_reel'),
    path('api/post_story/', PostStoryView.as_view(), name='post_story'),
    path('api/comment/', CommentView.as_view(), name='comment'),
    path('api/post_content/', PostContentAPIView.as_view(), name='post_content_api'),
    path('api/insights/', InsightsView.as_view(), name='insights'),
    path('api/instagram/user_media/', InstagramUserMediaView.as_view(), name='instagram_user_media'),
    path('api/instagram/user_insights/', InstagramUserInsightsView.as_view(), name='instagram_user_insights'),
    path('api/instagram/media_insights/<str:media_id>/', InstagramMediaInsightsView.as_view(), name='instagram_media_insights'),
    path('api/post_instagram_image/', PostInstagramImageView.as_view(), name='post_instagram_image'),
]
