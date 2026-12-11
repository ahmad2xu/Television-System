from collections.abc import Callable
from television import Television
from view import TVView


class Controller:
    """Connect television controls to the model."""

    def __init__(self, model: Television,
                 view: TVView) -> None:
        """Initialize the controller."""
        self.model = model
        self.view = view

        view.power.configure(
            command=lambda: self.run(model.toggle_power)
        )

        actions = {
            'Channel -': lambda: model.step_channel(-1),
            'Channel +': lambda: model.step_channel(1),
            'Volume -': lambda: model.change_volume(-1),
            'Volume +': lambda: model.change_volume(1),
            'Mute': model.mute,
            'Save Favorite': model.save_favorite,
            'Go to Favorite': model.go_favorite
        }

        for name, action in actions.items():
            view.buttons[name].configure(
                command=lambda action=action: self.run(action)
            )

        view.go.configure(
            command=lambda: self.run(self.direct_channel)
        )

        self.refresh()

    def direct_channel(self) -> None:
        """Read the channel number from the input."""
        channel = int(self.view.entry.get())
        self.model.set_channel(channel)

    def run(self, action: Callable[[], None]) -> None:
        """Run an action and handle invalid input."""
        try:
            action()
            self.view.message.configure(text='')

        except ValueError:
            self.view.message.configure(
                text='Please enter a whole channel number from 0 to 3.'
            )

        self.refresh()

    def refresh(self) -> None:
        """Update the television interface."""
        self.view.update(
            self.model.power,
            self.model.channel,
            self.model.volume,
            self.model.favorite
        )
