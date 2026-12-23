"""Entry point for the Space Fractions desktop game."""

from space_fractions.app import SpaceFractionsApp


def main():
    app = SpaceFractionsApp()
    app.mainloop()


if __name__ == "__main__":
    main()
