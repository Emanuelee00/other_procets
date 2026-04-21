#!/usr/bin/env python3
"""Cell class for maze generation."""

from __future__ import annotations


class Cell:
    """Cell in a maze."""

    def __init__(self, row: int, column: int) -> None:
        """Initialize a cell in a maze."""
        self.row = row
        self.column = column
        self.links = set()
        self.north: Cell | None = None
        self.east: Cell | None = None
        self.south: Cell | None = None
        self.west: Cell | None = None
        self.is_start: bool = False
        self.is_end: bool = False
        self.masked: bool = False

    def link(self, cell: Cell, bidi: bool = True):
        """Link this cell to another."""
        self.links.add(cell)
        if bidi:
            cell.link(self, False)
        return self

    def unlink(self, cell: Cell, bidi: bool = True):
        """Unlink this cell from another."""
        self.links.discard(cell)
        if bidi:
            cell.unlink(self, False)
        return self
    
    @property
    def get_links(self):
        """Return a list of linked cells."""
        return list(self.links)

    def is_linked(self, cell: Cell):
        """Return True if this cell is linked to the given cell."""
        return cell in self.links
    
    # @property
    def get_neighbors(self):
        """Return a list of neighboring cells."""
        neighbors = []
        if self.north:
            neighbors.append(self.north)
        if self.east:
            neighbors.append(self.east)
        if self.south:
            neighbors.append(self.south)
        if self.west:
            neighbors.append(self.west)
        return neighbors
