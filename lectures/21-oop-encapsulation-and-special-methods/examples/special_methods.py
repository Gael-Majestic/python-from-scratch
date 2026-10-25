# Lecture 21 - special methods make your objects work with Python's syntax.
# Run:  python lectures/21-oop-encapsulation-and-special-methods/examples/special_methods.py


class Plain:
    def __init__(self, cents):
        self.cents = cents


print("Without special methods:")
print(f"  print(Plain(500)) -> {Plain(500)}")
print(
    f"  Plain(500) == Plain(500) -> {Plain(500) == Plain(500)}   (compares identity: two different objects)"
)


class Money:
    """An amount of money stored in cents (exact, unlike floats)."""

    def __init__(self, cents):
        self.cents = cents

    def __repr__(self):  # for developers: repr(), the REPL, inside lists
        return f"Money({self.cents})"

    def __str__(self):  # for users: print(), str(), f-strings
        return f"R{self.cents / 100:,.2f}"

    def __eq__(self, other):  # ==
        return isinstance(other, Money) and self.cents == other.cents

    def __add__(self, other):  # +   (returns a NEW object, the originals are unchanged)
        return Money(self.cents + other.cents)

    def __lt__(self, other):  # <   (also lets sorted(), min() and max() work)
        return self.cents < other.cents


print("\nWith special methods:")
price, delivery = Money(1999), Money(500)
total = price + delivery  # Python runs price.__add__(delivery)
print(f"  print(total)            -> {total}")
print(f"  repr(total)             -> {total!r}")
print(f"  total == Money(2499)    -> {total == Money(2499)}")
print(f"  price < delivery        -> {price < delivery}")
prices = [Money(300), Money(100), Money(250)]
print(f"  sorted(prices)          -> {sorted(prices)}")
print(f"  max(prices)             -> {max(prices)}")


class Playlist:
    def __init__(self, name):
        self.name = name
        self._songs = []

    def add(self, song):
        self._songs.append(song)

    def __len__(self):  # len(playlist)
        return len(self._songs)

    def __contains__(self, song):  # "song" in playlist
        return song in self._songs

    def __iter__(self):  # for song in playlist
        return iter(self._songs)

    def __repr__(self):
        return f"Playlist({self.name!r}, {len(self)} songs)"


road_trip = Playlist("Road trip")
for song in ["Pata Pata", "Africa", "Jerusalema"]:
    road_trip.add(song)
print(f"\n{road_trip!r}")
print(f"  len(road_trip) = {len(road_trip)}")
print(f"  'Africa' in road_trip = {'Africa' in road_trip}")
print("  for song in road_trip:")
for song in road_trip:
    print(f"    {song}")

assert total == Money(2499) and str(total) == "R24.99" and sorted(prices)[0] == Money(100)
assert len(road_trip) == 3 and "Africa" in road_trip and list(road_trip)[0] == "Pata Pata"
assert Plain(500) != Plain(500)
