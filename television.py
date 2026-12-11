class Television:
    """Represent a television with channel and volume controls."""

    MIN_CHANNEL = 0
    MAX_CHANNEL = 3
    MIN_VOLUME = 0
    MAX_VOLUME = 10

    def __init__(self) -> None:
        """Initialize the television settings."""
        self.__power = False
        self.__channel = 0
        self.__volume = 5
        self.__muted = False
        self.__favorite = 0

    @property
    def power(self) -> bool:
        """Return the television power status."""
        return self.__power

    @property
    def channel(self) -> int:
        """Return the current channel number."""
        return self.__channel

    @property
    def volume(self) -> int:
        """Return the current volume level."""
        if self.__muted:
            return 0

        return self.__volume

    @property
    def favorite(self) -> int:
        """Return the saved favorite channel."""
        return self.__favorite

    def toggle_power(self) -> None:
        """Turn the television on or off."""
        self.__power = not self.__power

    def set_channel(self, channel: int) -> None:
        """Change the television to a valid channel."""
        if not self.__power:
            return

        if not self.MIN_CHANNEL <= channel <= self.MAX_CHANNEL:
            raise ValueError(
                "Enter a channel number from 0 to 3."
            )

        self.__channel = channel

    def step_channel(self, step: int) -> None:
        """Move to the next or previous channel."""
        if not self.__power:
            return

        new_channel = (
            self.__channel + step
        ) % (self.MAX_CHANNEL + 1)

        self.set_channel(new_channel)

    def change_volume(self, step: int) -> None:
        """Increase or decrease the television volume."""
        if not self.__power:
            return

        self.__volume = max(
            self.MIN_VOLUME,
            min(
                self.MAX_VOLUME,
                self.__volume + step
            )
        )

        self.__muted = False

    def mute(self) -> None:
        """Mute or unmute the television."""
        if self.__power:
            self.__muted = not self.__muted

    def save_favorite(self) -> None:
        """Save the current channel as a favorite."""
        if self.__power:
            self.__favorite = self.__channel

    def go_favorite(self) -> None:
        """Return to the saved favorite channel."""
        if self.__power:
            self.set_channel(self.__favorite)
