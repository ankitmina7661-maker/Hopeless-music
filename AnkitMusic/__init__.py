from AnkitMusic.core.bot import Ankit
from AnkitMusic.core.dir import dirr
from AnkitMusic.core.git import git
from AnkitMusic.core.userbot import Userbot
from AnkitMusic.misc import dbb, heroku

from .logging import LOGGER

dirr()
git()
dbb()
heroku()

app = Ankit()
userbot = Userbot()


from .platforms import *

Apple = AppleAPI()
Carbon = CarbonAPI()
SoundCloud = SoundAPI()
Spotify = SpotifyAPI()
Resso = RessoAPI()
Telegram = TeleAPI()
YouTube = YouTubeAPI()
