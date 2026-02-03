// api.tsx
import axios from 'axios';

const API_URL = 'http://localhost:8000/api'; // Replace with your Django API URL

// Post a message
export const postMessage = async (message: string) => {
  try {
    const response = await axios.post(`${API_URL}/post_message/`, { message });
    return response.data;
  } catch (error) {
    console.error('Error posting message:', error);
    throw error;
  }
};

// Post a photo
export const postPhoto = async (photo: string, caption: string) => {
  try {
    const response = await axios.post(`${API_URL}/post_photo/`, { photo, caption });
    return response.data;
  } catch (error) {
    console.error('Error posting photo:', error);
    throw error;
  }
};

// Post a reel
export const postReel = async (video: string, caption: string) => {
  try {
    const response = await axios.post(`${API_URL}/post_reel/`, { video, caption });
    return response.data;
  } catch (error) {
    console.error('Error posting reel:', error);
    throw error;
  }
};

// Post a story
export const postStory = async (image: string, caption: string) => {
  try {
    const response = await axios.post(`${API_URL}/post_story/`, { image, caption });
    return response.data;
  } catch (error) {
    console.error('Error posting story:', error);
    throw error;
  }
};

// Add a comment
export const addComment = async (postId: string, comment: string) => {
  try {
    const response = await axios.post(`${API_URL}/comment/`, { post_id: postId, comment });
    return response.data;
  } catch (error) {
    console.error('Error adding comment:', error);
    throw error;
  }
};

// Post content
export const postContent = async (contentType: string, mediaUrl: string, caption?: string) => {
  try {
    const response = await axios.post(`${API_URL}/post_content/`, { content_type: contentType, media_url: mediaUrl, caption });
    return response.data;
  } catch (error) {
    console.error('Error posting content:', error);
    throw error;
  }
};

// Get insights
export const getInsights = async (pageId: string, postId: string) => {
  try {
    const response = await axios.get(`${API_URL}/insights/`, { params: { page_id: pageId, post_id: postId } });
    return response.data;
  } catch (error) {
    console.error('Error getting insights:', error);
    throw error;
  }
};

// Get Instagram user media
export const getInstagramUserMedia = async () => {
  try {
    const response = await axios.get(`${API_URL}/instagram/user_media/`);
    return response.data;
  } catch (error) {
    console.error('Error getting Instagram user media:', error);
    throw error;
  }
};

// Get Instagram user insights
export const getInstagramUserInsights = async () => {
  try {
    const response = await axios.get(`${API_URL}/instagram/user_insights/`);
    return response.data;
  } catch (error) {
    console.error('Error getting Instagram user insights:', error);
    throw error;
  }
};

// Get Instagram media insights
export const getInstagramMediaInsights = async (mediaId: string) => {
  try {
    const response = await axios.get(`${API_URL}/instagram/media_insights/${mediaId}/`);
    return response.data;
  } catch (error) {
    console.error('Error getting Instagram media insights:', error);
    throw error;
  }
};

// Post Instagram image
export const postInstagramImage = async (imageUrl: string, caption: string) => {
  try {
    const response = await axios.post(`${API_URL}/post_instagram_image/`, { image_url: imageUrl, caption });
    return response.data;
  } catch (error) {
    console.error('Error posting Instagram image:', error);
    throw error;
  }
};
