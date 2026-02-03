# posting_content.py

import time
from .defines import makeApiCall  # Assuming you have a function for making API calls

def createMediaObject(params):
    """ Create media object """
    url = params['endpoint_base'] + params['instagram_account_id'] + '/media'
    endpointParams = {
        'caption': params['caption'],
        'access_token': params['access_token']
    }

    if params['media_type'] == 'IMAGE':
        endpointParams['image_url'] = params['media_url']
    else:
        endpointParams['media_type'] = params['media_type']
        endpointParams['video_url'] = params['media_url']
    
    return makeApiCall(url, endpointParams, 'POST')

def getMediaObjectStatus(mediaObjectId, params):
    """ Check the status of a media object """
    url = params['endpoint_base'] + '/' + mediaObjectId
    endpointParams = {
        'fields': 'status_code',
        'access_token': params['access_token']
    }
    return makeApiCall(url, endpointParams, 'GET')

def publishMedia(mediaObjectId, params):
    """ Publish content """
    url = params['endpoint_base'] + params['instagram_account_id'] + '/media_publish'
    endpointParams = {
        'creation_id': mediaObjectId,
        'access_token': params['access_token']
    }
    return makeApiCall(url, endpointParams, 'POST')

def getContentPublishingLimit(params):
    """ Get the API limit for the user """
    url = params['endpoint_base'] + params['instagram_account_id'] + '/content_publishing_limit'
    endpointParams = {
        'fields': 'config,quota_usage',
        'access_token': params['access_token']
    }
    return makeApiCall(url, endpointParams, 'GET')
