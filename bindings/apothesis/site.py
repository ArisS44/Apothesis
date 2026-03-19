"""
Apothesis Python interface — Layer 2: Pythonic wrapper for Site.

This module wraps the raw C++ Site bindings (Layer 1) exposed by
``_apothesis_core.Site`` and provides a user-friendly, Pythonic API
with properties, keyword arguments, and ``__repr__`` support.
"""

from __future__ import annotations
from typing import List, Optional

from _apothesis_core import Site as _Site


class Site:
    """A lattice site in the Apothesis simulation.

    Parameters
    ----------
    id : int, optional
        Unique identifier for this site (default 0).
    height : int, optional
        Initial height of the site (default 0).
    label : str, optional
        Species label on this site (default ``""``).

    Examples
    --------
    >>> from apothesis import Site
    >>> s = Site(id=0, height=5, label="CO*")
    >>> s.height
    5
    >>> s.label
    'CO*'
    >>> s.occupied = True
    >>> s.occupied
    True
    """

    def __init__(
        self,
        id: int = 0,
        height: int = 0,
        label: str = "",
    ) -> None:
        self._core = _Site()
        self._core.setID(id)
        self._core.setHeight(height)
        if label:
            self._core.setLabel(label)

    # --- Properties (Pythonic access) ----------------------------------------

    @property
    def id(self) -> int:
        """Unique identifier of this site."""
        return self._core.getID()

    @id.setter
    def id(self, value: int) -> None:
        self._core.setID(value)

    @property
    def height(self) -> int:
        """Height of this site."""
        return self._core.getHeight()

    @height.setter
    def height(self, value: int) -> None:
        self._core.setHeight(value)

    @property
    def label(self) -> str:
        """Species label currently on this site."""
        return self._core.getLabel()

    @label.setter
    def label(self, value: str) -> None:
        self._core.setLabel(value)

    @property
    def below_label(self) -> str:
        """Species label of the layer below this site."""
        return self._core.getBelowLabel()

    @below_label.setter
    def below_label(self, value: str) -> None:
        self._core.setBelowLabel(value)

    @property
    def occupied(self) -> bool:
        """Whether this site is occupied by an adsorbed species."""
        return self._core.isOccupied()

    @occupied.setter
    def occupied(self, value: bool) -> None:
        self._core.setOccupied(value)

    @property
    def num_neighbors(self) -> int:
        """Number of active neighbors (height-dependent)."""
        return self._core.getNeighsNum()

    @property
    def is_lower_step(self) -> bool:
        """Whether this site belongs to the lower step edge."""
        return self._core.isLowerStep()

    @property
    def is_higher_step(self) -> bool:
        """Whether this site belongs to the higher step edge."""
        return self._core.isHigherStep()

    # --- Methods -------------------------------------------------------------

    def increase_height(self, amount: int = 1) -> None:
        """Increase site height by *amount*."""
        self._core.increaseHeight(amount)

    def decrease_height(self, amount: int = 1) -> None:
        """Decrease site height by *amount*."""
        self._core.decreaseHeight(amount)

    # --- Dunder methods ------------------------------------------------------

    def __repr__(self) -> str:
        occ = "occupied" if self.occupied else "vacant"
        return f"Site(id={self.id}, height={self.height}, label='{self.label}', {occ})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Site):
            return NotImplemented
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)
