import csv
class Song:
	def __init__ (self, title, artist, duration):
		self.title = title
		self.artist = artist
		self.duration = duration
	def __str__(self):
		return self.title
class Playlist:
	def __init__ (self, name):
		self.name = name
		self.songs = []
	def add_song(self,songs):
		self.songs.append(songs)
	def get_total_duration(self):
		total_seconds = sum(song.duration for song in self.songs)
		minutes, seconds = divmod(total_seconds,60)
		return minutes, seconds
	def find_by_artist(self, artist_name):
		indices = [i for i, x in enumerate(self.songs) if x == artist_name]
		print(indices)
		return(self.songs[len(indices)])
	def print_playlist(self):
		print(self.name.upper())
		for each in self.songs:
			print(each)
	def load_songs(self,filename):
		with open(filename, mode="r", encoding="utf=8") as file:
			reader = csv.DictReader(file)
			for row in reader:
				song = Song(row["Title"], row["Artist"], int(row["Duration"]))
				self.add_song(song)


def main():
    playlist = Playlist("My Playlist")
    playlist.load_songs("songs.csv")
    playlist.add_song(Song("My Fav Song", "Megabytes", 250))
    playlist.print_playlist()
    playlist.get_total_duration()
    playlist.find_by_artist("Null Pointer")
main()
