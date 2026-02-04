
import os

# Load bot configuration from environment variables to avoid committing secrets.
# Set either AUDIO_NIKAL_BOT_API_KEY / AUDIO_NIKAL_CHAT_ID or BOT_API_KEY / CHAT_ID.
BOT_API_KEY = os.environ.get('AUDIO_NIKAL_BOT_API_KEY') or os.environ.get('BOT_API_KEY')
CHAT_ID = os.environ.get('AUDIO_NIKAL_CHAT_ID') or os.environ.get('CHAT_ID')

if not BOT_API_KEY or not CHAT_ID:
	raise RuntimeError(
		'Missing configuration: set AUDIO_NIKAL_BOT_API_KEY and AUDIO_NIKAL_CHAT_ID environment variables'
	)
