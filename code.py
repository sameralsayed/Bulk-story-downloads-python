import instaloader  # pip install instaloader
import os
from datetime import datetime

def bulk_download_instagram_stories(username, download_dir='./downloads/stories', login_username=None, login_password=None):
    """
    Bulk download all current Instagram Stories from a username.
    
    Args:
    username (str): Instagram username to download Stories from.
    download_dir (str): Directory to save the Stories (default: './downloads/stories').
    login_username (str, optional): Your Instagram username for login (required for private accounts).
    login_password (str, optional): Your Instagram password for login.
    
    Returns:
    int: Number of Stories downloaded if successful, -1 otherwise.
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs(download_dir, exist_ok=True)
        
        # Initialize Instaloader
        L = instaloader.Instaloader(
            download_video_thumbnails=False,
            compress_json=False,
            filename_pattern='{profile}_{date_utc}_UTC_{time_utc}_UTC_{shortcode}',
            dirname_pattern='{profile}',
            download_geotags=False
        )
        
        # Login if credentials provided (for private or rate-limited access)
        if login_username and login_password:
            L.login(login_username, login_password)
            print(f"Logged in as {login_username}")
        
        # Get profile and download Stories
        profile = instaloader.Profile.from_username(L.context, username)
        story_items = L.get_stories([profile.userid])
        
        downloaded_count = 0
        for story in story_items:
            for node in story.get_items():
                L.download_storyitem(node, target=download_dir)
                downloaded_count += 1
        
        print(f"Bulk download complete! {downloaded_count} Stories saved to {download_dir}")
        return downloaded_count
        
    except Exception as e:
        print(f"Error during bulk download: {e}")
        return -1

# Example usage
if __name__ == "__main__":
    USERNAME = "example_username"  # Replace with target Instagram username
    DOWNLOAD_DIR = "./downloads/stories"
    
    # Optional: For private accounts or to avoid rate limits
    # LOGIN_USER = "your_instagram_username"
    # LOGIN_PASS = "your_instagram_password"
    # bulk_download_instagram_stories(USERNAME, DOWNLOAD_DIR, LOGIN_USER, LOGIN_PASS)
    
    # For public accounts
    bulk_download_instagram_stories(USERNAME, DOWNLOAD_DIR)