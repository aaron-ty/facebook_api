from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import (
    PostMessageSerializer, PostPhotoSerializer, PostReelSerializer,
    PostStorySerializer, CommentSerializer, PostContentSerializer, PostInstagramImageSerializer
)
import facebook as fb
from django.conf import settings
from .facebook_utils import (
    post_photo_to_fb, comment_on_post, get_post_metrics_insights, 
    get_feed, get_page_fan_count, get_page_impressions, 
    get_multiple_insights, get_post_metrics
)
from .posting_content import createMediaObject, getMediaObjectStatus, publishMedia, getContentPublishingLimit
import time
from .defines import (
    getCreds, getUserMedia, getUserInsights, getMediaInsights
)

ACCESS_TOKEN = settings.ACCESS_TOKEN

class PostMessageView(APIView):
    def post(self, request):
        message = request.data.get('message')
        if message:
            graph = fb.GraphAPI(ACCESS_TOKEN)
            graph.put_object("me", "feed", message=message)
            return Response({"status": "Message posted successfully!"}, status=status.HTTP_201_CREATED)
        return Response({"error": "Message is required."}, status=status.HTTP_400_BAD_REQUEST)

class PostPhotoView(APIView):
    def post(self, request):
        photo = request.data.get('photo')
        caption = request.data.get('caption')
        if photo and caption:
            post_photo_to_fb(ACCESS_TOKEN, photo, caption)
            return Response({"status": "Photo posted successfully!"}, status=status.HTTP_201_CREATED)
        return Response({"error": "Photo and caption are required."}, status=status.HTTP_400_BAD_REQUEST)

class PostReelView(APIView):
    def post(self, request):
        video = request.data.get('video')
        caption = request.data.get('caption')
        if video and caption:
            # Implement logic to post reel to Facebook
            return Response({"status": "Reel posted successfully!"}, status=status.HTTP_201_CREATED)
        return Response({"error": "Video and caption are required."}, status=status.HTTP_400_BAD_REQUEST)

class PostStoryView(APIView):
    def post(self, request):
        image = request.data.get('image')
        caption = request.data.get('caption')
        if image and caption:
            # Implement logic to post story to Facebook
            return Response({"status": "Story posted successfully!"}, status=status.HTTP_201_CREATED)
        return Response({"error": "Image and caption are required."}, status=status.HTTP_400_BAD_REQUEST)

class CommentView(APIView):
    def post(self, request):
        post_id = request.data.get('post_id')
        comment = request.data.get('comment')
        if post_id and comment:
            comment_on_post(ACCESS_TOKEN, post_id, comment)
            return Response({"status": "Comment added successfully!"}, status=status.HTTP_201_CREATED)
        return Response({"error": "Post ID and comment are required."}, status=status.HTTP_400_BAD_REQUEST)

class PostContentAPIView(APIView):
    def post(self, request):
        content_type = request.data.get('content_type')
        media_url = request.data.get('media_url')
        caption = request.data.get('caption', '')

        if content_type and media_url:
            params = getCreds()
            params['media_type'] = content_type.upper()
            params['media_url'] = media_url
            params['caption'] = caption

            media_response = createMediaObject(params)
            media_object_id = media_response['json_data']['id']
            media_status_code = 'IN_PROGRESS'

            while media_status_code != 'FINISHED':
                status_response = getMediaObjectStatus(media_object_id, params)
                media_status_code = status_response['json_data']['status_code']
                time.sleep(5)

            publish_response = publishMedia(media_object_id, params)
            return Response({'status': 'Content posted successfully!'}, status=201)
        return Response({"error": "Content type and media URL are required."}, status=status.HTTP_400_BAD_REQUEST)
        
class InsightsView(APIView):
    def get(self, request):
        page_id = request.query_params.get('page_id')
        post_id = request.query_params.get('post_id')
        if not page_id or not post_id:
            return Response({"error": "page_id and post_id are required"}, status=status.HTTP_400_BAD_REQUEST)
        
        feed = get_feed(ACCESS_TOKEN, page_id)
        fan_count = get_page_fan_count(ACCESS_TOKEN, page_id)
        impressions = get_page_impressions(ACCESS_TOKEN, page_id)
        metrics = "page_impressions_unique,page_impressions_paid"
        multiple_insights = get_multiple_insights(ACCESS_TOKEN, page_id, metrics)
        post_metrics = "post_reactions_like_total,post_reactions_love_total,post_reactions_wow_total"
        post_metrics_insights = get_post_metrics(ACCESS_TOKEN, post_id, post_metrics)
        
        data = {
            'feed': feed,
            'fan_count': fan_count,
            'impressions': impressions,
            'multiple_insights': multiple_insights,
            'post_metrics_insights': post_metrics_insights,
        }
        return Response(data, status=status.HTTP_200_OK)
    
class InstagramUserMediaView(APIView):
    def get(self, request):
        try:
            params = getCreds()
            response = getUserMedia(params)
            return Response(response['json_data'], status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class InstagramUserInsightsView(APIView):
    def get(self, request):
        try:
            params = getCreds()
            response = getUserInsights(params)
            return Response(response['json_data'], status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class InstagramMediaInsightsView(APIView):
    def get(self, request, media_id):
        try:
            params = getCreds()
            params['latest_media_id'] = media_id
            response = getMediaInsights(params)
            return Response(response['json_data'], status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class PostInstagramImageView(APIView):
    def post(self, request):
        image_url = request.data.get('image_url')
        caption = request.data.get('caption')
        
        if image_url and caption:
            params = {
                'endpoint_base': 'https://graph.instagram.com/',
                'instagram_account_id': '17841466857173651',
                'access_token': ACCESS_TOKEN,
            }
            params['media_type'] = 'IMAGE'
            params['media_url'] = image_url
            params['caption'] = caption
            
            response = createMediaObject(params)
            if response.get('json_data') and response['json_data'].get('id'):
                return Response({"status": "Image posted successfully on Instagram!"}, status=status.HTTP_201_CREATED)
            return Response({"error": "Failed to post image on Instagram."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response({"error": "Image URL and caption are required."}, status=status.HTTP_400_BAD_REQUEST)