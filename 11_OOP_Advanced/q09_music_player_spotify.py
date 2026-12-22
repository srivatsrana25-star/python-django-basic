# 9. Create a MusicPlayer class and subclass Spotify to override play method.


class MusicPlayer:
    def play(self, song: str) -> None:
        print(f"Playing '{song}' on a generic music player.")


class Spotify(MusicPlayer):
    def play(self, song: str) -> None:
        print(f"Streaming '{song}' on Spotify with high-quality audio!")


if __name__ == "__main__":
    player = MusicPlayer()
    spotify = Spotify()
    player.play("Shape of You")
    spotify.play("Blinding Lights")
