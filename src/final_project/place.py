import random


class Place:
    def __init__(self, place_id, host_id, city):
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        size = self.city.size
        row, col = divmod(self.place_id, size)   # place_id = row * size + col

        # 1. Neighbours: up to 8 surrounding cells, fewer on the border
        self.neighbours = []
        for dr in (-1, 0, 1): #-1 (down) 0(same) 1(up) for the rows
            for dc in (-1, 0, 1): #-1 (previous) 0(same) 1(next) for the columns
                if dr == 0 and dc == 0: #the same cell is not a neighbour (is the individual)
                    continue
                r, c = row + dr, col + dc #position is calculated
                if 0 <= r < size and 0 <= c < size: #there are some positions that do not exist
                    self.neighbours.append(r * size + c)

        # 2. Area: 0 = bottom-left, 1 = bottom-right, 2 = top-left, 3 = top-right
        half = size // 2
        self.area = (2 if row >= half else 0) + (1 if col >= half else 0)

        # 3. Nightly rate drawn from the area's interval
        low, high = self.city.area_rates[self.area]
        self.rate = random.uniform(low, high)

        # 4. Price history: {step: sale price}
        self.price = {0: 900 * self.rate}

    def update_occupancy(self):
        same_area = [p.rate for p in self.city.places if p.area == self.area]
        mean_rate = sum(same_area) / len(same_area)

        if self.rate > mean_rate:
            self.occupancy = random.randint(5, 15)
        else:
            self.occupancy = random.randint(10, 20)