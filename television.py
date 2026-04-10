class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

  def __init__(self) -> None:
    """Sets default values for the TV."""
    self.__status = False
    self.__muted = False
    self.__volume = Television.MIN_VOLUME
    self.__channel = Television.MIN_CHANNEL

  def power(self) -> None:
    """Turns the TV on or off."""
    self.__status = not self.__status

  def mute(self) -> None:
    """Mutes or unmutes the TV."""
    if self.__status:
      self.__muted = not self.__muted

  def channel_up(self) -> None:
    """Increases channel or wraps to minimum."""
    if self.status:
      self.__channel += 1
      if self.__channel > Television.MAX_CHANNEL:
        self.__channel = Television.MIN_CHANNEL

  def channel_down(self) -> None:
    """Decreases channel or wraps to maximum."""
    if self.__status:
      self.channel -= 1
      if self.__channel < Television.MIN_CHANNEL:
        self.__channel = Television.MAX_CHANNEL

  def volume_up(self) -> None:
    """Increases volume and unmutes if needed."""
    if self.__status:
      if self.__muted:
        self.__muted = False
      if self.__volume < Television.MAX_VOLUME:
        self.__volume += 1

  def volume_down(self) -> None:
    """Decreases volume and unmutes if needed."""
    if self.__status:
      if self.__muted:
        self.__muted = False
      if self.__volume > Television.MIN_VOLUME:
        self.__volume -= 1

  def __str__(self) -> str:
    """Returns the TV state as a string."""
    return f"Power = {self.__status), Channel = {self.__channel}, Volume = {self.__volume}"
