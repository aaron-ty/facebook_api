# facebook_utils.py
import facebook as fb
from django.conf import settings

ACCESS_TOKEN = settings.ACCESS_TOKEN

def post_photo_to_fb(access_token, photo, caption):
    graph = fb.GraphAPI(access_token)
    photo_data = photo.read()
    graph.put_photo(image=photo_data, message=caption)

def comment_on_post(access_token, post_id, comment):
    graph = fb.GraphAPI(access_token)
    graph.put_comment(object_id=post_id, message=comment)

def get_post_metrics_insights(access_token, post_id):
    graph = fb.GraphAPI(access_token)
    metrics = "post_reactions_like_total,post_reactions_love_total,post_reactions_wow_total"
    return graph.get_object(id=post_id, fields=metrics)

def get_feed(access_token, page_id):
    graph = fb.GraphAPI(access_token)
    return graph.get_connections(id=page_id, connection_name='feed')

def get_page_fan_count(access_token, page_id):
    graph = fb.GraphAPI(access_token)
    return graph.get_object(id=page_id, fields='fan_count')

def get_page_impressions(access_token, page_id):
    graph = fb.GraphAPI(access_token)
    return graph.get_object(id=page_id, fields='impressions')

def get_multiple_insights(access_token, page_id, metrics):
    graph = fb.GraphAPI(access_token)
    return graph.get_object(id=page_id, fields=metrics)

def get_post_metrics(access_token, post_id, metrics):
    graph = fb.GraphAPI(access_token)
    return graph.get_object(id=post_id, fields=metrics)
