import sys
import vlc
import signal

player = None

if len(sys.argv) != 2:
    print("Usage: python play_sound.py <path_to_audio_file>")
    sys.exit(1)

file_path = sys.argv[1]
print("Playing audio file:", file_path)

# Create a new instance of the VLC player
player = vlc.MediaPlayer(file_path)

# Start playing the media
player.play()

try:
    # Keep the main thread alive, otherwise signals are not caught
    import time
    while True:
        time.sleep(0.1)
except KeyboardInterrupt:
    print("Playback interrupted by user")
    player.stop()

