#!/usr/bin/env python3
"""Bitmap index — fast analytical queries on low-cardinality columns."""
import sys

class BitmapIndex:
    def __init__(self):
        self.bitmaps = {}
        self.row_count = 0
    def build(self, column_name, values):
        self.row_count = len(values)
        self.bitmaps[column_name] = {}
        for i, v in enumerate(values):
            if v not in self.bitmaps[column_name]:
                self.bitmaps[column_name][v] = [0] * self.row_count
            self.bitmaps[column_name][v][i] = 1
    def eq(self, col, val):
        return self.bitmaps.get(col, {}).get(val, [0]*self.row_count)
    def and_bitmaps(self, a, b):
        return [x & y for x, y in zip(a, b)]
    def or_bitmaps(self, a, b):
        return [x | y for x, y in zip(a, b)]
    def not_bitmap(self, a):
        return [1 - x for x in a]
    def count(self, bitmap):
        return sum(bitmap)
    def rows(self, bitmap):
        return [i for i, b in enumerate(bitmap) if b]

if __name__ == "__main__":
    colors = ["red","blue","red","green","blue","red","green","blue","red","blue"]
    sizes = ["S","M","L","M","S","L","M","S","M","L"]
    idx = BitmapIndex()
    idx.build("color", colors)
    idx.build("size", sizes)
    red = idx.eq("color", "red")
    medium = idx.eq("size", "M")
    red_and_m = idx.and_bitmaps(red, medium)
    not_blue = idx.not_bitmap(idx.eq("color", "blue"))
    print(f"Data: {len(colors)} rows")
    print(f"  Red items: {idx.count(red)} at rows {idx.rows(red)}")
    print(f"  Medium items: {idx.count(medium)} at rows {idx.rows(medium)}")
    print(f"  Red AND Medium: {idx.count(red_and_m)} at rows {idx.rows(red_and_m)}")
    print(f"  NOT Blue: {idx.count(not_blue)} at rows {idx.rows(not_blue)}")
