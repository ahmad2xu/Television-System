import tkinter as tk
from tkinter import ttk
from pathlib import Path
from PIL import Image, ImageTk


class TVView:
    """Display the television interface."""

    SCREEN_WIDTH = 400
    SCREEN_HEIGHT = 220

    def __init__(self, root: tk.Tk) -> None:
        """Create the television window."""
        root.title('Television System')
        root.geometry('460x660')
        root.resizable(False, False)
        root.configure(padx=18, pady=18)

        self.screen = tk.Label(root, bg='black')
        self.screen.pack()

        self.status = tk.Label(root, text='TV Off')
        self.status.pack(pady=8)

        self.volume_label = tk.Label(
            root,
            text='Volume: 0/10'
        )
        self.volume_label.pack()

        self.volume_bar = ttk.Progressbar(
            root,
            orient='horizontal',
            length=400,
            mode='determinate',
            maximum=10,
            value=0
        )
        self.volume_bar.pack(pady=(4, 12))

        self.power = tk.Button(root, text='Power')
        self.power.pack(fill='x')

        controls = tk.Frame(root)
        controls.pack(pady=8)

        self.buttons = {}

        button_names = [
            'Channel -',
            'Channel +',
            'Volume -',
            'Volume +',
            'Mute',
            'Save Favorite',
            'Go to Favorite'
        ]

        for i, name in enumerate(button_names):
            button = tk.Button(
                controls,
                text=name,
                width=15
            )

            button.grid(
                row=i // 2,
                column=i % 2,
                padx=3,
                pady=3
            )

            self.buttons[name] = button

        self.entry = tk.Entry(root)
        self.entry.pack()

        self.go = tk.Button(
            root,
            text='Go to Channel (0-3)'
        )
        self.go.pack(pady=4)

        self.message = tk.Label(
            root,
            text='',
            wraplength=400
        )
        self.message.pack(pady=5)

        self.images = {}

        image_names = [
            'off',
            'channel0',
            'channel1',
            'channel2',
            'channel3'
        ]

        for name in image_names:
            path = (
                Path(__file__).parent
                / 'images'
                / (name + '.png')
            )

            self.images[name] = self.load_image(path)

    def load_image(self, path: Path) -> ImageTk.PhotoImage:
        """Resize and center an image on the TV screen."""
        with Image.open(path) as source:
            image = source.convert('RGB')

        image.thumbnail(
            (self.SCREEN_WIDTH, self.SCREEN_HEIGHT),
            Image.Resampling.LANCZOS
        )

        background = Image.new(
            'RGB',
            (self.SCREEN_WIDTH, self.SCREEN_HEIGHT),
            'black'
        )

        x = (self.SCREEN_WIDTH - image.width) // 2
        y = (self.SCREEN_HEIGHT - image.height) // 2

        background.paste(image, (x, y))

        return ImageTk.PhotoImage(background)

    def update(self, power: bool, channel: int,
               volume: int, favorite: int) -> None:
        """Update the television display and volume bar."""

        image_name = (
            f'channel{channel}' if power else 'off'
        )

        self.screen.configure(
            image=self.images[image_name]
        )

        if power:
            self.status.configure(
                text=f'Channel: {channel} | '
                     f'Favorite: {favorite}'
            )

            self.volume_label.configure(
                text=f'Volume: {volume}/10'
            )

            self.volume_bar.configure(value=volume)

        else:
            self.status.configure(text='TV Off')
            self.volume_label.configure(text='Volume: 0/10')
            self.volume_bar.configure(value=0)

        for button in [
            *self.buttons.values(),
            self.entry,
            self.go
        ]:
            button.configure(
                state='normal' if power else 'disabled'
            )
